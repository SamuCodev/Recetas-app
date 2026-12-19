import { Outlet } from "react-router-dom";
import { NavBar } from "./components/NavBar";

export const AppRecetas = () => {
	return (
		<div className="flex min-h-screen font-[poppins]">
			<NavBar />
			<main className="flex-1 min-w-0 bg-amber-50">
				<Outlet />
			</main>
		</div>
	);
};
