"""Solve and visualize a fictional two-product linear program."""

from argparse import ArgumentParser
from itertools import combinations
from math import atan2
from pathlib import Path

# Each row means a*x + b*y <= c; the first two impose nonnegativity.
CONSTRAINTS = [(-1, 0, 0), (0, -1, 0), (1, 1, 6), (2, 1, 9), (0, 1, 4)]


def vertices(constraints):
    points = set()
    for (a, b, c), (d, e, f) in combinations(constraints, 2):
        det = a * e - b * d
        if det == 0:
            continue
        x, y = (c * e - b * f) / det, (a * f - c * d) / det
        if all(i * x + j * y <= k + 1e-9 for i, j, k in constraints):
            points.add((x, y))
    return points


def contribution(point):
    x, y = point
    return 4 * x + 3 * y


def render(points, optimum):
    center_x = sum(x for x, _ in points) / len(points)
    center_y = sum(y for _, y in points) / len(points)
    ordered = sorted(points, key=lambda p: atan2(p[1] - center_y, p[0] - center_x))

    def screen(point):
        return 55 + 62 * point[0], 350 - 62 * point[1]

    polygon = ' '.join(f'{x:g},{y:g}' for x, y in map(screen, ordered))
    x, y = screen(optimum)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 470 400" role="img" aria-labelledby="title">
<title id="title">Feasible production region and its highest-contribution point</title>
<rect width="470" height="400" fill="white"/>
<text x="55" y="42" font-family="sans-serif" font-size="20">Two-product production planning</text>
<path d="M55 65 V350 H430" fill="none" stroke="#334155"/>
<polygon points="{polygon}" fill="#bae6fd" stroke="#0369a1" stroke-width="2"/>
<circle cx="{x:g}" cy="{y:g}" r="6" fill="#9a3412"/>
<text x="{x+12:g}" y="{y-8:g}" font-family="sans-serif" fill="#9a3412">Optimum ({optimum[0]:g}, {optimum[1]:g})</text>
<text x="370" y="379" font-family="sans-serif">Product A</text>
<text x="8" y="82" font-family="sans-serif">B</text>
</svg>'''


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('feasible_region.svg'))
    args = parser.parse_args()
    points = vertices(CONSTRAINTS)
    optimum = max(points, key=contribution)
    args.output.write_text(render(points, optimum), encoding='utf-8')
    print(f'Optimum: ({optimum[0]:g}, {optimum[1]:g}); contribution = {contribution(optimum):g}')


if __name__ == '__main__':
    main()
