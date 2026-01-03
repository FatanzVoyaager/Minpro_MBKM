async function loadData(host, chart) {
    try {
        const res = await fetch(`/data/${host}`);
        if (!res.ok) throw new Error(`HTTP error ${res.status}`);
        const data = await res.json();
        console.log(host, data);

        const labels = data.delay ? data.delay.map((_, i) => i + 1) : [];
        chart.data.labels = labels;

        chart.data.datasets[0].data = data.delay?.map(d => Number(d.value)) || [];
        chart.data.datasets[1].data = data.loss?.map(d => Number(d.value)) || [];
        // chart.data.datasets[2].data = data.ber?.map(d => Number(d.value)) || [];
        // chart.data.datasets[3].data = data.rx_signal?.map(d => Number(d.value)) || [];
        // chart.data.datasets[4].data = data.tx_signal?.map(d => Number(d.value)) || [];
        // chart.data.datasets[5].data = data.link_status?.map(d => Number(d.value)) || [];

        chart.update();
    } catch (err) {
        console.error("Error loading data for", host, err);
    }
}

function makeChart(id, title) {
    return new Chart(document.getElementById(id), {
        type: 'line',
        data: {
            labels: [],
            datasets: [
                { label: 'Delay (ms)', borderColor: 'red', data: [], tension: 0.2 },
                { label: 'Packet Loss (%)', borderColor: 'orange', data: [], tension: 0.2 },
                // { label: 'BER', borderColor: 'blue', data: [], tension: 0.2 },
                // { label: 'RX Signal (dBm)', borderColor: 'green', data: [], tension: 0.2 },
                // { label: 'TX Signal (dBm)', borderColor: 'purple', data: [], tension: 0.2 },
                // { label: 'Link Status', borderColor: 'black', data: [], stepped: true }
            ]
        },
        options: {
            responsive: true,
            interaction: { mode: 'index', intersect: false },
            stacked: false,
            plugins: { title: { display: true, text: title } },
            scales: {
                y: { beginAtZero: true }
            }
        }
    });
}

const chartA = makeChart("chartA", "GI Sawahan");
const chartB = makeChart("chartB", "GITET Krian");

setInterval(() => {
    loadData("GI_Sawahan", chartA);
    loadData("GITET_Krian", chartB);
}, 4000);