const form = document.getElementById("predict-form");

form.addEventListener("submit", async (e) => {
    e.preventDefault(); // prevent page reload

    const device_age_months = parseInt(document.getElementById("device_age_months").value);
    const battery_capacity_mah = parseInt(document.getElementById("battery_capacity_mah").value);
    const avg_screen_on_hours_per_day = parseFloat(document.getElementById("avg_screen_on_hours_per_day").value);
    const avg_charging_cycles_per_week = parseFloat(document.getElementById("avg_charging_cycles_per_week").value);
    const fast_charging_usage_percent = parseFloat(document.getElementById("fast_charging_usage_percent").value);
    const overnight_charging_freq_per_week = parseFloat(document.getElementById("overnight_charging_freq_per_week").value);
    const gaming_hours_per_week = parseFloat(document.getElementById("gaming_hours_per_week").value);
    const video_streaming_hours_per_week = parseFloat(document.getElementById("video_streaming_hours_per_week").value);
    const signal_strength_avg = document.getElementById("signal_strength_avg").value;

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                device_age_months,
                battery_capacity_mah,
                avg_screen_on_hours_per_day,
                avg_charging_cycles_per_week,
                fast_charging_usage_percent,
                overnight_charging_freq_per_week,
                gaming_hours_per_week,
                video_streaming_hours_per_week,
                signal_strength_avg,
            })
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }
        
        const data = await response.json();
        const recommended_action = document.getElementById("recommended-action");
        const battery_percentage = document.getElementById("battery-percentage");
        recommended_action.textContent = "Recommended action: " + data.recommended_action;
        battery_percentage.textContent = "Battery percentage: " + data.battery_percentage;
    } catch (err) {
        const recommended_action = document.getElementById("recommended-action");
        const battery_percentage = document.getElementById("battery-percentage");
        recommended_action.textContent = "Error: " + err.message;
        battery_percentage.textContent = "Error: " + err.message;
    }
});