import { useState } from "react";

function ChatInput({ onSend }) {
  const [input, setInput] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();

    if (!input.trim()) return;

    onSend(input.trim());
    setInput("");
  };

  return (
    <form className="chat-input-area" onSubmit={handleSubmit}>
      <input
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="Ask for an Omega under $5000..."
      />
      <button type="submit">Send</button>
    </form>
  );
}

export default ChatInput;
