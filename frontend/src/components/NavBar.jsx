import { IconChefHat, IconBook, IconPlus } from "@tabler/icons-react";
import { Link } from "react-router-dom";

export const NavBar = () => {
	return (
		<nav className="bg-amber-100 h-screen w-60 shrink-0 sticky top-0 left-0 flex flex-col gap-4 p-4">
			<div className="flex items-center justify-center text-2xl gap-2 font-semibold border-b-2 border-amber-950 p-2 mb-5 text-amber-950">
				<IconChefHat size={28} stroke={2} />
				<h2>Mis recetas</h2>
			</div>
			<Link
				to={"/recetas"}
				className="flex w-full items-center justify-center gap-2 p-3 border-2 border-amber-950 rounded-xl bg-amber-50 text-amber-950 font-semibold transition-all duration-300 hover:bg-amber-950 hover:text-amber-50"
			>
				<IconBook size={22} stroke={2} />
				Recetas
			</Link>
			<Link
				to={"/recetas/create"}
				className="flex w-full items-center justify-center gap-2 p-3 border-2 border-amber-950 rounded-xl bg-amber-50 text-amber-950 font-semibold transition-all duration-300 hover:bg-amber-950 hover:text-amber-50"
			>
				<IconPlus size={22} stroke={2} />
				Crear receta
			</Link>
		</nav>
	);
};
