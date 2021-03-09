import React from "react";

export interface ReleaseRow {
  id: number;
  module_title: string;
  unlock_date: string;
  due_date: string | null;
}
