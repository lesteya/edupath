import React, { useState } from "react";

export interface ThreadItem {
  id: number;
  title: string;
  author_name: string;
  is_resolved: boolean;
  replies: Array<{ id: number; author_name: string; body: string; is_accepted_answer: boolean }>;
}
