appointments = []

def book_appointment(doctor, time):

    for appt in appointments:
        if appt["doctor"] == doctor and appt["time"] == time:
            return "That slot is already booked. Please choose another time."

    new_appt = {
        "doctor": doctor,
        "time": time
    }

    appointments.append(new_appt)

    return f"Appointment confirmed with {doctor} at {time}."


def cancel_appointment():

    if not appointments:
        return "No appointments found."

    appointments.pop()

    return "Your appointment has been cancelled."


def reschedule_appointment():

    if not appointments:
        return "No appointment found to reschedule."

    appointments[-1]["time"] = "11:00 AM"

    return "Your appointment has been rescheduled to 11:00 AM."