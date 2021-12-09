import React, { useState } from "react";

export interface ThreadItem {
  id: number;
  title: string;
  author_name: string;
  is_resolved: boolean;
  replies: Array<{ id: number; author_name: string; body: string; is_accepted_answer: boolean }>;
}

interface Props {
  threads: ThreadItem[];
  onReply: (threadId: number, body: string) => Promise<void>;
}

export const DiscussionForum: React.FC<Props> = ({ threads, onReply }) => {
  const [drafts, setDrafts] = useState<Record<number, string>>({});

  const submitReply = async (threadId: number) => {
    const text = (drafts[threadId] || "").trim();
    if (!text) return;
    await onReply(threadId, text);
    setDrafts((prev) => ({ ...prev, [threadId]: "" }));
  };

  return (
    <section className="discussion-forum">
      <h3>Lesson Discussions</h3>
      {threads.map((t) => (
        <article key={t.id} className="thread-card">
          <header>
            <strong>{t.title}</strong>
            <span className="muted">by {t.author_name}</span>
            {t.is_resolved && <span className="badge badge--green">Resolved</span>}
          </header>
          <ul className="reply-list">
            {t.replies.map((r) => (
              <li key={r.id} className={r.is_accepted_answer ? "reply reply--accepted" : "reply"}>
                <strong>{r.author_name}</strong>: {r.body}
              </li>
            ))}
          </ul>
          <div className="reply-composer">
            <input
              placeholder="Write a reply..."
              value={drafts[t.id] || ""}
              onChange={(e) => setDrafts((prev) => ({ ...prev, [t.id]: e.target.value }))}
            />
            <button type="button" onClick={() => submitReply(t.id)}>Reply</button>
          </div>
        </article>
      ))}
    </section>
  );
};
