def optimize_resources(df):
    recommendations = []

    for _, row in df.iterrows():
        demand = row["Current_Patients"] + row["Daily_Admissions"]
        capacity = row["Beds_Available"]
        staff = row["Staff_Available"]

        shortage = demand - capacity

        if shortage > 5:
            status = "Critical Priority"
            action = (
                f"Severe shortage of {shortage} beds detected. "
                "Immediate reallocation of beds or emergency expansion required."
            )
            impact = "High risk to patient safety and service continuity"

        elif shortage > 0:
            status = "High Priority"
            action = (
                f"Bed shortage of {shortage}. "
                "Recommend temporary bed reallocation from low-demand wards."
            )
            impact = "Potential delays in patient admission"

        elif staff < demand / 2:
            status = "Medium Priority"
            action = (
                "Staffing levels may be insufficient for projected demand. "
                "Recommend staff reassignment or overtime scheduling."
            )
            impact = "Increased staff workload and burnout risk"

        else:
            status = "Stable"
            action = "Resources sufficient. Continue monitoring operations."
            impact = "Operations running within safe capacity"

        recommendations.append({
            "Ward": row["Ward"],
            "Projected Demand": demand,
            "Bed Capacity": capacity,
            "Staff Available": staff,
            "Priority Level": status,
            "Recommended Action": action,
            "Operational Impact": impact
        })

    return recommendations
