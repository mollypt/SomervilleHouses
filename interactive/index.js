const houses = {};
const cellSize = 2;

const HUE_NAMES = [
    "purple", "red", "red-orange", "orange", "yellow-orange",
     "green-cyan",
    "cyan", "blue-cyan", "blue"
];

d3.csv("../hues_by_address.csv").then(data => {

    // 1. Map hue label → column index
    const hueIndex = new Map(HUE_NAMES.map((h, i) => [h, i]));

    // 2. Build structured data
    data.forEach(d => {
        const hue = d.hue;

        // skip unknown hues safely
        if (!hueIndex.has(hue)) return;

        if (!houses[hue]) {
            houses[hue] = [];
        }

        houses[hue].push({
            hue,
            col: hueIndex.get(hue),
            address: d.address,
            lab: {
                l: +d.l,
                a: +d.a,
                b: +d.b
            }
        });
    });

    // Object.keys(houses).forEach(hue =>{
    //     houses[hue].sort((a, b) => a.lab.l - b.lab.l);
    // })

    // 3. Flatten for rendering
    const houseArray = Object.values(houses).flat();
    const svg = d3.select(".blocks");

    const countsByHue = new Map();
    const currentRow = new Map();
    const chartHeight = 750;
    
    houseArray.forEach(d => {
        countsByHue.set(d.col, (countsByHue.get(d.col) || 0) + 1);
    });
    
    svg.selectAll("rect")
        .data(houseArray)
        .enter()
        .append("rect")
        .attr("x", d => d.col * cellSize*6)
        .attr("y", d => {
            const row = currentRow.get(d.col) || 0;
            currentRow.set(d.col, row + 1);
    
            return chartHeight - (row + 1) * cellSize;
        })
        .attr("width", cellSize*6)
        .attr("height", cellSize)
        .attr("fill", d => d3.lab(d.lab.l, d.lab.a, d.lab.b).formatHex());
    })