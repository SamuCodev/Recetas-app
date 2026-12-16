import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "./style.css";
import { AppRecetas } from "./AppRecetas";

createRoot(document.getElementById("root")).render(
    <StrictMode>
        <AppRecetas />
    </StrictMode>,
);
