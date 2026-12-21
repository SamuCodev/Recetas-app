import { useState } from "react";
import { Card } from "../components/Card";

export const Recetas = () => {
	const [recetasActuales, setRecetasActuales] = useState([
		{
			nombre: "Arepa con queso",
			numIngredientes: 4,
			imgRecetaUrl:
				"https://www.cocina-colombiana.com/base/stock/Recipe/arepas-blancas-con-queso/arepas-blancas-con-queso_web.jpg",
		},
		{
			nombre: "Salchipapa",
			numIngredientes: 3,
			imgRecetaUrl: "",
		},
		{
			nombre: "Pizza",
			numIngredientes: 5,
			imgRecetaUrl: "",
		},
		{
			nombre: "Arroz con pollo",
			numIngredientes: 6,
			imgRecetaUrl: "",
		},
		{
			nombre: "Tacos",
			numIngredientes: 4,
			imgRecetaUrl: "",
		},
	]);

	return (
		<div className="m-4 p-4">
			<div className="p-2  mb-4">
				<h1 className="font-semibold text-4xl text-amber-950 ">
					Recetas disponibles
				</h1>
			</div>
			<div className="grid grid-cols-3 gap-3 p-2">
				{recetasActuales.map((receta) => (
					<Card
						key={receta.nombre}
						nombre={receta.nombre}
						numIngredientes={receta.numIngredientes}
						imgRecetaUrl={receta.imgRecetaUrl}
					/>
				))}
			</div>
		</div>
	);
};
