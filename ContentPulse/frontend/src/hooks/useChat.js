import { useState, useRef } from 'react'
import { endpoints } from '../services/api'

export const useChat = () => {
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const messagesEndRef = useRef(null)

  const sendMessage = async (question) => {
    try {
      setLoading(true)
      setError(null)

      // Add user message
      setMessages(prev => [...prev, {
        id: Date.now(),
        role: 'user',
        content: question,
        timestamp: new Date().toISOString(),
      }])

      // Get response
      const response = await endpoints.chat(question)
      const chatData = response.data.chat

      // Add assistant message
      setMessages(prev => [...prev, {
        id: Date.now() + 1,
        role: 'assistant',
        content: chatData.answer || 'No answer available',
        confidence: chatData.confidence,
        insights: chatData.key_insights || [],
        recommendations: chatData.recommendations || [],
        timestamp: new Date().toISOString(),
      }])

      // Scroll to bottom
      setTimeout(() => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
      }, 100)
    } catch (err) {
      setError(err.message || 'Failed to get response')
      console.error('Chat error:', err)
    } finally {
      setLoading(false)
    }
  }

  const clearMessages = () => {
    setMessages([])
    setError(null)
  }

  return {
    messages,
    loading,
    error,
    sendMessage,
    clearMessages,
    messagesEndRef,
  }
}

export default useChat
