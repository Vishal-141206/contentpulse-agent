"""
Helper functions and utilities for ContentPulse.
Includes logging configuration, error handling, and data validation.
"""
import logging
import logging.config
import functools
import traceback
from datetime import datetime
from typing import Dict, Any, Callable, Optional
from pathlib import Path


# ============================================================================
# LOGGER CONFIGURATION
# ============================================================================

def configure_logger(
    name: str = "contentpulse",
    log_level: str = "INFO",
    log_file: Optional[str] = None
) -> logging.Logger:
    """
    Configure and return a logger instance.

    Args:
        name: Logger name
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Optional file path for file logging

    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)

    # Set level
    level = getattr(logging, log_level.upper(), logging.INFO)
    logger.setLevel(level)

    # Remove existing handlers to avoid duplicates
    logger.handlers = []

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)

    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler (optional)
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


# Create default logger
logger = configure_logger(log_level="INFO")


# ============================================================================
# DECORATORS & ERROR HANDLING
# ============================================================================

def handle_service_errors(func: Callable) -> Callable:
    """
    Decorator to wrap service methods with error handling.
    Logs errors and re-raises with context.

    Args:
        func: Function to wrap

    Returns:
        Wrapped function with error handling
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            logger.debug(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
            result = func(*args, **kwargs)
            logger.info(f"{func.__name__} completed successfully")
            return result
        except ValueError as e:
            logger.error(f"Validation error in {func.__name__}: {str(e)}")
            logger.debug(traceback.format_exc())
            raise
        except Exception as e:
            logger.error(f"Unexpected error in {func.__name__}: {str(e)}")
            logger.debug(traceback.format_exc())
            raise

    return wrapper


def create_error_response(
    error_msg: str,
    detail: str = "",
    status_code: int = 500
) -> Dict[str, Any]:
    """
    Create standardized error response.

    Args:
        error_msg: Error title/type
        detail: Detailed error message
        status_code: HTTP status code

    Returns:
        Formatted error response dictionary
    """
    return {
        'error': error_msg,
        'detail': detail or error_msg,
        'status_code': status_code,
        'timestamp': datetime.now().isoformat(),
    }


def create_success_response(
    data: Dict[str, Any],
    message: str = "Success"
) -> Dict[str, Any]:
    """
    Create standardized success response.

    Args:
        data: Response data
        message: Success message

    Returns:
        Formatted success response dictionary
    """
    return {
        'success': True,
        'message': message,
        'data': data,
        'timestamp': datetime.now().isoformat(),
    }


# ============================================================================
# LOGGING FUNCTIONS
# ============================================================================

def log_request(
    endpoint: str,
    method: str,
    details: Optional[Dict[str, Any]] = None
) -> None:
    """
    Log API request at INFO level.

    Args:
        endpoint: API endpoint path
        method: HTTP method (GET, POST, etc.)
        details: Optional request details
    """
    msg = f"{method} {endpoint}"
    if details:
        msg += f" - {details}"
    logger.info(msg)


def log_error(
    endpoint: str,
    error: Exception,
    context: str = ""
) -> None:
    """
    Log API error at ERROR and DEBUG levels.

    Args:
        endpoint: API endpoint where error occurred
        error: Exception object
        context: Additional context information
    """
    logger.error(f"Error in {endpoint}: {str(error)}")
    if context:
        logger.error(f"Context: {context}")
    logger.debug(f"Traceback: {traceback.format_exc()}")


def log_service_call(
    service_name: str,
    method_name: str,
    details: Optional[Dict[str, Any]] = None
) -> None:
    """
    Log service method call at DEBUG level.

    Args:
        service_name: Name of service class
        method_name: Name of method being called
        details: Optional call details
    """
    msg = f"{service_name}.{method_name}"
    if details:
        msg += f" - {details}"
    logger.debug(msg)


# ============================================================================
# DATA VALIDATION
# ============================================================================

class DataValidator:
    """Validation utilities for data integrity checks."""

    @staticmethod
    def validate_topic(topic: str, valid_topics: list) -> bool:
        """
        Validate topic against allowed values.

        Args:
            topic: Topic to validate
            valid_topics: List of allowed topics

        Returns:
            True if valid, False otherwise
        """
        return topic in valid_topics

    @staticmethod
    def validate_format(format_type: str, valid_formats: list) -> bool:
        """
        Validate content format against allowed values.

        Args:
            format_type: Format to validate
            valid_formats: List of allowed formats

        Returns:
            True if valid, False otherwise
        """
        return format_type in valid_formats

    @staticmethod
    def validate_audience(audience: str, valid_audiences: list) -> bool:
        """
        Validate audience segment against allowed values.

        Args:
            audience: Audience to validate
            valid_audiences: List of allowed audiences

        Returns:
            True if valid, False otherwise
        """
        return audience in valid_audiences

    @staticmethod
    def validate_non_empty_string(value: str, field_name: str = "field") -> str:
        """
        Validate string is not empty or whitespace.

        Args:
            value: String to validate
            field_name: Name of field (for error messages)

        Returns:
            Trimmed string if valid

        Raises:
            ValueError: If string is empty or whitespace
        """
        if not value or not value.strip():
            raise ValueError(f"{field_name} cannot be empty")
        return value.strip()

    @staticmethod
    def validate_positive_int(value: int, field_name: str = "field") -> int:
        """
        Validate integer is positive.

        Args:
            value: Integer to validate
            field_name: Name of field (for error messages)

        Returns:
            Integer if valid

        Raises:
            ValueError: If integer is not positive
        """
        if value < 0:
            raise ValueError(f"{field_name} must be non-negative")
        return value

    @staticmethod
    def validate_float_range(
        value: float,
        min_val: float = 0.0,
        max_val: float = 1.0,
        field_name: str = "field"
    ) -> float:
        """
        Validate float is within range.

        Args:
            value: Float to validate
            min_val: Minimum allowed value
            max_val: Maximum allowed value
            field_name: Name of field (for error messages)

        Returns:
            Float if valid

        Raises:
            ValueError: If float is outside range
        """
        if not (min_val <= value <= max_val):
            raise ValueError(f"{field_name} must be between {min_val} and {max_val}")
        return value


# ============================================================================
# METRICS CALCULATION
# ============================================================================

class MetricsCalculator:
    """Metrics calculation utilities."""

    @staticmethod
    def calculate_performance_score(
        views: int,
        engagement: float,
        conversions: int
    ) -> float:
        """
        Calculate composite performance score.

        Weighting:
        - 50% engagement rate
        - 30% views
        - 20% conversions

        Args:
            views: Number of views
            engagement: Engagement rate (0-1)
            conversions: Number of conversions

        Returns:
            Performance score (0-1)
        """
        # Normalize and weight
        norm_views = min(views / 50000, 1.0) if views > 0 else 0.0
        norm_engagement = min(engagement / 0.15, 1.0) if engagement > 0 else 0.0
        norm_conversions = min(conversions / 500, 1.0) if conversions > 0 else 0.0

        score = (
            norm_engagement * 0.5 +
            norm_views * 0.3 +
            norm_conversions * 0.2
        )

        # Clamp to 0-1 range
        return min(max(score, 0.0), 1.0)

    @staticmethod
    def calculate_trend(current: float, previous: float) -> Dict[str, Any]:
        """
        Calculate trend from previous to current value.

        Args:
            current: Current value
            previous: Previous value

        Returns:
            Trend information with direction and percentage change
        """
        if previous == 0:
            return {
                'trend': 'new',
                'change_pct': 0,
                'direction': 'up' if current > 0 else 'neutral',
            }

        change_pct = ((current - previous) / previous) * 100
        direction = 'up' if change_pct > 0 else 'down'

        # Categorize trend
        if change_pct > 10:
            trend = 'growth'
        elif change_pct < -10:
            trend = 'decline'
        else:
            trend = 'stable'

        return {
            'trend': trend,
            'change_pct': round(change_pct, 2),
            'direction': direction,
        }

    @staticmethod
    def safe_divide(
        numerator: float,
        denominator: float,
        default: float = 0.0
    ) -> float:
        """
        Safely divide with zero handling.

        Args:
            numerator: Dividend
            denominator: Divisor
            default: Default value if denominator is 0

        Returns:
            Result of division or default value
        """
        if denominator == 0:
            return default
        return numerator / denominator


# ============================================================================
# FORMATTING UTILITIES
# ============================================================================

def format_percentage(value: float, decimals: int = 2) -> str:
    """
    Format value as percentage string.

    Args:
        value: Value to format (0-1)
        decimals: Number of decimal places

    Returns:
        Formatted percentage string
    """
    return f"{value * 100:.{decimals}f}%"


def format_number(value: int) -> str:
    """
    Format number with thousands separator.

    Args:
        value: Number to format

    Returns:
        Formatted number string
    """
    return f"{value:,}"


def format_timestamp(dt: Optional[datetime] = None) -> str:
    """
    Format datetime as ISO string.

    Args:
        dt: Datetime object (uses current time if None)

    Returns:
        ISO format timestamp string
    """
    if dt is None:
        dt = datetime.now()
    return dt.isoformat()
