import axios from "axios"

const API_URL = "http://127.0.0.1:8000/voice"

export const sendMessage = async (text) => {

  const response = await axios.post(API_URL, {
    user_id: "demo_user",
    text: text
  })

  return response.data
}