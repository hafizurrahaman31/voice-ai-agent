appointments = []

def check_availability(doctor, date):
    
    # Example slots
    slots = ["10:00 AM", "2:00 PM", "4:00 PM"]
    
    booked_slots = [
        appt["time"]
        for appt in appointments
        if appt["doctor"] == doctor and appt["date"] == date
    ]

    available_slots = [slot for slot in slots if slot not in booked_slots]

    return available_slots


def book_appointment(patient_id, doctor, date, time):

    appointment = {
        "patient_id": patient_id,
        "doctor": doctor,
        "date": date,
        "time": time,
        "status": "booked"
    }

    appointments.append(appointment)

    return appointment