import { useState } from "react";
import ChatMessage from "./ChatMessage";
import ChatInput from "./ChatInput";
import { sendMessage } from "../services/api";

function ChatBox() {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      text: "Welcome to Precision Vintage Watches. I'd be happy to help you discover the right vintage watch. Tell me what you're looking for.",
    },
  ]);

  const handleSend = async (userMessage) => {
    setMessages((prev) => [
      ...prev,
      {
        role: "user",
        text: userMessage,
      },
    ]);

    const reply = await sendMessage(userMessage);

    setMessages((prev) => [
      ...prev,
      {
        role: "assistant",
        text: reply,
      },
    ]);
  };

  return (
    <section className="chat-container">
      <div className="chat-header">
        <p className="eyebrow">Precision Vintage Watches</p>
        <h1>PVW Concierge</h1>
        <p className="subtitle">
          A demo AI shopping assistant for vintage watch discovery.
        </p>
      </div>

      <div className="chat-window">
        {messages.map((message, index) => (
          <ChatMessage key={index} role={message.role} text={message.text} />
        ))}
      </div>

      <ChatInput onSend={handleSend} />
    </section>
  );
}

export default ChatBox;
