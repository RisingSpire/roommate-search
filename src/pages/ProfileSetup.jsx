/* Collects a name and 5 slider answers (1-10), then saves them into the profiles table 
tied to the logged-in user's ID, then navigates to /dashboard.*/

import { useState } from 'react'
import { supabase } from '../supabaseClient'
import { useNavigate } from 'react-router-dom'

const questions = [
  { key: 'sleep_schedule', label: 'Sleep Schedule (1 = night owl, 10 = early bird)' },
  { key: 'cleanliness', label: 'Cleanliness (1 = messy, 10 = neat freak)' },
  { key: 'noise_tolerance', label: 'Noise Tolerance (1 = need silence, 10 = love noise)' },
  { key: 'guests_frequency', label: 'Guests Over (1 = never, 10 = always)' },
  { key: 'study_habits', label: 'Study Habits (1 = study elsewhere, 10 = study in room)' },
]

export default function ProfileSetup() {
  const [name, setName] = useState('')
  const [answers, setAnswers] = useState({})
  const navigate = useNavigate()

  async function handleSubmit(e) {
    e.preventDefault()

    const { data: { user } } = await supabase.auth.getUser()

    if (!user) {
      alert('You need to be logged in.')
      return
    }

    const { error } = await supabase.from('profiles').upsert({
      id: user.id,
      name,
      answers,
    })

    if (error) {
      alert(error.message)
      return
    }

    navigate('/dashboard')
  }

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-6">
      <form onSubmit={handleSubmit} className="bg-white p-8 rounded-xl shadow-md w-96">
        <h1 className="text-2xl font-bold mb-4">Housing Profile</h1>
        <input
          placeholder="Your name"
          value={name}
          onChange={(e) => setName(e.target.value)}
          className="w-full border rounded p-2 mb-4"
        />
        {questions.map((q) => (
          <div key={q.key} className="mb-4">
            <label className="text-sm font-medium">{q.label}</label>
            <input
              type="range"
              min="1"
              max="10"
              value={answers[q.key] || 5}
              onChange={(e) =>
                setAnswers({ ...answers, [q.key]: parseInt(e.target.value) })
              }
              className="w-full"
            />
            <div className="text-right text-sm text-gray-500">
              {answers[q.key] || 5}
            </div>
          </div>
        ))}
        <button className="w-full bg-blue-600 text-white rounded p-2 font-semibold">
          Submit & Find Matches
        </button>
      </form>
    </div>
  )
}