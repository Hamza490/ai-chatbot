import React, { useState } from 'react'

export default function ChatBot() {
  const [msg, setMsg] = useState("");
  const [reply, setReply] = useState("");

  async function sendMessage(){
    try{
      const res = await fetch("http://localhost:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json"},
        body: JSON.stringify({message:msg})
      });
      
      const data = await res.json();
      setReply(data.reply);
    }

    catch (err: any) {
      setReply("Error: " + err.message);
    }
  }


return (
    <div style={{ fontFamily: "system-ui, Arial", padding: 20 }}>
      <input
        value={msg}
        onChange={(e) => setMsg(e.target.value)}
        placeholder="Type your message..."
        style={{ padding: 8, width: 300 }}
      />
      <button onClick={sendMessage} style={{ marginLeft: 8 }}>
        Send
      </button>
      <div style={{ marginTop: 12 }}>{reply}</div>
    </div>
  );
}