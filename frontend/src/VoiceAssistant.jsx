import { useState } from "react"
import { sendMessage } from "./api"

function VoiceAssistant(){

  const [message,setMessage] = useState("")
  const [response,setResponse] = useState("")
  const [loading,setLoading] = useState(false)

  const handleSend = async () => {

    if(!message) return

    setLoading(true)

    try{

      const data = await sendMessage(message)

      setResponse(data.text_response)

    }catch(error){

      setResponse("Server error")

    }

    setLoading(false)

  }

  return(

    <div className="card">

      <h2>Voice AI Appointment Agent</h2>

      <p className="subtitle">
        Book appointments using AI
      </p>

      <input
      placeholder="Example: Book appointment tomorrow"
      value={message}
      onChange={(e)=>setMessage(e.target.value)}
      />

      <button onClick={handleSend}>
        {loading ? "Processing..." : "Send"}
      </button>

      {response && (
        <div className="response">
          <b>Agent:</b>
          <p>{response}</p>
        </div>
      )}

    </div>

  )

}

export default VoiceAssistant