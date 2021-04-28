import React, { useEffect, useRef, useState } from "react";
import { useParams } from "react-router-dom";

import { coursesApi } from "../api/lms";
import { Course, Lesson } from "../types/lms";
import { formatDuration } from "../utils/streaks";
import { LiveQAPanel } from "./LiveQAPanel";

export const LessonPlayer: React.FC = () => {
  return <section className="lessonplayer" />;
};
