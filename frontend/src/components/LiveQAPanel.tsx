import React, { useState } from "react";

import { useRoomSocket } from "../hooks/useRoomSocket";

export const LiveQAPanel: React.FC<{ courseSlug: string }> = ({ courseSlug }) => {
  const { messages, members, connected, sendMessage } = useRoomSocket(courseSlug);
  const [draft, setDraft] = useState("");

  const handleSend = (e: React.FormEvent) => {
    e.preventDefault();
    if (!draft.trim()) return;
    sendMessage(draft);
    setDraft("");
  };

  return (
    <section className="qa-panel">
      <header className="qa-panel__header">
        <h3>Live Q&A ({members.length} online)</h3>
        <span className={connected ? "status-dot status-dot--on" : "status-dot"}>
          {connected ? "Connected" : "Reconnecting"}
        </span>
      </header>
      <ul className="qa-messages">
        {messages.map((m) => (
          <li key={m.id} className={m.is_pinned ? "qa-msg qa-msg--pinned" : "qa-msg"}>
            <strong>{m.author}</strong>: {m.body}
          </li>
        ))}
      </ul>
      <form className="qa-form" onSubmit={handleSend}>
        <input
          placeholder="Ask a question about this lesson..."
          value={draft}
          onChange={(e) => setDraft(e.target.value)}
        />
        <button type="submit" className="btn btn--primary" disabled={!connected}>Send</button>
      </form>
    </section>
  );
};
