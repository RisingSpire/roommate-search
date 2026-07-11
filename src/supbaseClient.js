import { createClient } from '@supabase/supabase-js'

const supabaseUrl = 'https://vlrqzqxzsmabmgfsuroj.supabase.co/rest/v1/'
const supabaseAnonKey = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InZscnF6cXh6c21hYm1nZnN1cm9qIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODM3Njg1MTksImV4cCI6MjA5OTM0NDUxOX0.aSAPN28RYYuIuI0IXW7A0sRQAzCEcEs_2-zvcXWn1Uc'

export const supabase = createClient(supabaseUrl, supabaseAnonKey)