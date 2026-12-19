import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter, Route, Routes, Navigate } from "react-router-dom";
import "./style.css";
import { AppRecetas } from "./AppRecetas";
import { Recetas } from "./pages/Recetas";
import { CreateReceta } from "./pages/CreateReceta";

createRoot(document.getElementById("root")).render(
	<StrictMode>
		<BrowserRouter>
			<Routes>
				<Route path="/" element={<AppRecetas />}>
					<Route
						index
						element={<Navigate to={"/recetas"} replace />}
					/>
					<Route path="recetas" element={<Recetas />} />
					<Route path="recetas/create" element={<CreateReceta />} />
				</Route>
			</Routes>
		</BrowserRouter>
	</StrictMode>,
);
