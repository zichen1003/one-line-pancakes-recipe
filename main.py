import os

LINE = (
    "Mix 1 cup flour, 2 tsp baking powder, ¼ tsp soda, ½ tsp salt into "
    "¾ cup buttermilk, 1 yolk, 2 tbsp oil; rest 10 min, fold in whipped "
    "white, fry ¼-cup mounds medium-low till bubbles pop, flip once."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
