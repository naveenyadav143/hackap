document.getElementById('addHouseholdForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const name = householdInput.value.trim();
    if (!name) {
        alert("Enter a valid household name");
        return;
    }

    const res = await fetch(apiUrl, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': csrftoken
        },
        body: JSON.stringify({ name })
    });

    if (!res.ok) {
        const errorText = await res.text();
        console.error('Server error:', errorText);
        alert('❌ Failed to add household. Please check input.');
        return;
    }

    householdInput.value = '';
    fetchHouseholds();
});
