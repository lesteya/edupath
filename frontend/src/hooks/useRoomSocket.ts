import { useCallback, useEffect, useRef, useState } from "react";

import { liveApi } from "../api/lms";
import { QAMessageItem } from "../types/lms";

export function useRoomSocket(courseSlug: string) {
  const [messages, setMessages] = useState<QAMessageItem[]>([]);
  const [members, setMembers] = useState<string[]>([]);
  const [connected, setConnected] = useState(false);
  const socketRef = useRef<WebSocket | null>(null);

  useEffect(() => {
    if (!courseSlug) return undefined;

    liveApi.history(courseSlug).then((res) => {
      setMessages(res.data.messages || []);
      setMembers(res.data.online_members || []);
    });

    const proto = window.location.protocol === "https:" ? "wss" : "ws";
    const ws = new WebSocket(`${proto}://${window.location.host}/ws/courses/${courseSlug}/qa/`);
    socketRef.current = ws;

    ws.onopen = () => setConnected(true);
    ws.onclose = () => setConnected(false);
    ws.onmessage = (event) => {
      const payload = JSON.parse(event.data);
      if (payload.event === "message") {
        setMessages((prev) => [...prev, payload.data]);
      } else if (payload.event === "presence") {
        setMembers(payload.members || []);
      }
    };

    return () => {
      ws.close();
      socketRef.current = null;
    };
  }, [courseSlug]);

  const sendMessage = useCallback((body: string) => {
    if (socketRef.current && socketRef.current.readyState === WebSocket.OPEN && body.trim()) {
      socketRef.current.send(JSON.stringify({ action: "post_message", body: body.trim() }));
    }
  }, []);

  return { messages, members, connected, sendMessage };
}
