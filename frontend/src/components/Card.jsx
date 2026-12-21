export const Card = ({ nombre, numIngredientes, imgRecetaUrl }) => {
	return (
		<div
			key={nombre}
			className="border-2 border-amber-950 rounded-lg bg-amber-50 w-96 h-30 min-w-50 min-h-10 md:grid-cols-2 flex justify-between transition-all duration-300 hover:border-l-8 hover:cursor-pointer hover:border-l-emerald-600"
		>
			<div className="flex-1 w-full overflow-hidden object-cover">
				<img src={imgRecetaUrl} alt="foto-receta" />
			</div>
			<div className="p-2 flex-2 text-end">
				<h2 className="font-semibold text-xl text-amber-950 mb-2">
					{nombre}
				</h2>
				<h4 className="text-amber-950 font-medium">
					{numIngredientes} Ingredientes
				</h4>
			</div>
		</div>
	);
};
