async function getDistrictData() {

    const district = document.getElementById("districtInput").value;

    if (district === "") {
        alert("Please enter a district name.");
        return;
    }

    const response = await fetch(
        `https://hungersense-ai.onrender.com/district/${district}`
    );

    const data = await response.json();

    if (data.error) {
        document.getElementById("result").innerHTML =
            `<h3>${data.error}</h3>`;
        return;
    }

    document.getElementById("result").innerHTML = `
        <h2>${data.district}</h2>

        <p><strong>Risk Level:</strong> ${data.risk_level}</p>

        <p><strong>Risk Score:</strong> ${data.risk_score}</p>

        <p><strong>Families Needing Assistance:</strong> ${data.families_needing_assistance}</p>

        <p><strong>Reason:</strong><br>${data.reason}</p>

        <p><strong>Recommended Action:</strong><br>${data.recommended_action}</p>
    `;
}
