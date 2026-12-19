import { Card } from "../components/Card";

export const Recetas = () => {
	return (
		<div className="m-4 p-4">
			<div className="p-2  mb-4">
				<h1 className="font-semibold text-4xl text-amber-950 ">
					Recetas disponibles
				</h1>
			</div>
			<div className="grid grid-cols-3 gap-3 p-2">
				<Card />
				<Card />
				<Card />
				<Card />
				<Card />
				<Card />
			</div>
		</div>
	);
};
