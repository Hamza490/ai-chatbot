import React, { useState } from 'react'

export default function ChatBot() {
  const [msg, setMsg] = useState("");
  const [reply, setReply] = useState("");
const [conversation, setConversation] = useState<{ role: string; content: string }[]>([]);

  async function sendMessage(){
      setConversation(prev => [...prev, { role: "user", content: msg }]);

    try{
      const res = await fetch("http://localhost:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json"},
        body: JSON.stringify({message:msg})
      });
      
      const data = await res.json();
      setConversation(prev => [...prev, { role: "assistant", content: data.reply }]);


      setReply(data.reply);
      setMsg(""); // clear input after send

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
       <div style={{ marginTop: 12 }}>
        {conversation.map((m, i) => (
          <div
            key={i}
            style={{
              textAlign: m.role === "user" ? "right" : "left",
              background: m.role === "user" ? "#daf5ff" : "#f0f0f0",
              padding: 8,
              margin: "4px 0",
              borderRadius: 6,
              maxWidth: "75%",
              alignSelf: m.role === "user" ? "flex-end" : "flex-start",
            }}
          >
            {m.content}
          </div>
        ))}
      </div>
    </div>
  );
}