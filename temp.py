from tkinter import *
from tkinter import ttk
import requests
# Example usage: Replace 'city_name' with an actual city or remove this line if not needed yet
def get_data():
    city = city_name.get()
    data = requests.get("https://api.openweathermap.org/data/2.5/weather?q=" + city + "&appid=f796fc5a95e91f261642994184e4d900").json()
    name_label.config(text=data["weather"][0]["main"])



# Main Window
win = Tk()  
win.title("Temp INFO")
win.config(bg="skyblue")
win.geometry("500x00")  # Increased height

# Title Label
name_label = Label(win, text="Nitish weather info", font=("Times New Roman", 25, "bold"), bg="skyblue")
name_label.place(x=25, y=30, height=50, width=450)

# State List
state_district_map = {
    "Andaman and Nicobar Islands": ["Nicobar", "North and Middle Andaman", "South Andaman"],
    "Andhra Pradesh": ["Anantapur", "Chittoor", "East Godavari", "Guntur", "Kadapa"],
    "Arunachal Pradesh": ["Tawang", "Itanagar", "Ziro"],
    "Assam": ["Guwahati", "Dibrugarh", "Silchar"],
    "Bihar": ["Patna", "Gaya", "Muzaffarpur", "Bhagalpur"],
    "Chhattisgarh": ["Raipur", "Bilaspur", "Durg"],
    "Chandigarh": ["Chandigarh"],
    "Dadra and Nagar Haveli and Daman and Diu": ["Daman", "Diu", "Silvassa"],
    "Delhi": ["New Delhi", "Central Delhi", "North Delhi", "South Delhi"],
    "Goa": ["North Goa", "South Goa"],
    "Gujarat": ["Ahmedabad", "Surat", "Vadodara", "Rajkot"],
    "Haryana": ["Gurgaon", "Faridabad", "Panipat", "Ambala"],
    "Himachal Pradesh": ["Shimla", "Manali", "Kullu"],
    "Jammu and Kashmir": ["Srinagar", "Jammu", "Anantnag"],
    "Jharkhand": ["Ranchi", "Jamshedpur", "Dhanbad"],
    "Karnataka": ["Bengaluru", "Mysuru", "Mangalore", "Hubli"],
    "Kerala": ["Thiruvananthapuram", "Kochi", "Kozhikode"],
    "Ladakh": ["Leh", "Kargil"],
    "Lakshadweep": ["Kavaratti"],
    "Madhya Pradesh": ["Bhopal", "Indore", "Jabalpur", "Gwalior"],
    "Maharashtra": ["Mumbai", "Pune", "Nagpur", "Nashik"],
    "Manipur": ["Imphal", "Thoubal"],
    "Meghalaya": ["Shillong", "Tura"],
    "Mizoram": ["Aizawl", "Lunglei"],
    "Nagaland": ["Kohima", "Dimapur"],
    "Odisha": ["Bhubaneswar", "Cuttack", "Puri"],
    "Puducherry": ["Puducherry", "Karaikal", "Mahe", "Yanam"],
    "Punjab": ["Ludhiana", "Amritsar", "Jalandhar"],
    "Rajasthan": ["Jaipur", "Udaipur", "Jodhpur", "Kota"],
    "Sikkim": ["Gangtok"],
    "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai", "Tiruchirappalli"],
    "Telangana": ["Hyderabad", "Warangal", "Karimnagar"],
    "Tripura": ["Agartala"],
    "Uttar Pradesh": ["Lucknow", "Kanpur", "Varanasi", "Agra"],
    "Uttarakhand": ["Dehradun", "Haridwar", "Nainital"],
    "West Bengal": ["Kolkata", "Howrah", "Darjeeling", "Asansol"]

}

states = list(state_district_map.keys())

# State ComboBox
state_label = Label(win, text="Select State:", font=("Times New Roman", 14, "bold"), bg="skyblue")
state_label.place(x=25, y=90)
city_name = StringVar()
state_combo = ttk.Combobox(win, values=states, font=("Times New Roman", 14),textvariable=city_name)
state_combo.place(x=180, y=90, height=30, width=250)

# District ComboBox
district_label = Label(win, text="Select District:", font=("Times New Roman", 14, "bold"), bg="skyblue")
district_label.place(x=25, y=140)
district_combo = ttk.Combobox(win, font=("Times New Roman", 14))
district_combo.place(x=180, y=140, height=30, width=250)

# On State Change, Update Districts
def update_districts(event):
    selected_state = state_combo.get()
    districts = state_district_map.get(selected_state, [])
    district_combo['values'] = districts
    district_combo.set('')  # Clear previous selection

state_combo.bind("<<ComboboxSelected>>", update_districts)

# Done Button
done_button = Button(win, text="Done", font=("Times New Roman", 16, "bold"), bg="green", fg="white",
                     command=lambda: print("State:", state_combo.get(), "District:", district_combo.get()))
done_button.place(x=185, y=190, height=40, width=150)

# Weather Info Labels
Label(win, text="Weather Climate:", font=("Times New Roman", 14, "bold"), bg="skyblue").place(x=25, y=260)
Label(win, text="Weather Description:", font=("Times New Roman", 14, "bold"), bg="skyblue").place(x=25, y=300)
Label(win, text="Temperature:", font=("Times New Roman", 14, "bold"), bg="skyblue").place(x=25, y=340)
Label(win, text="Temp Min:", font=("Times New Roman", 14, "bold"), bg="skyblue").place(x=25, y=380)
Label(win, text="Temp Max:", font=("Times New Roman", 14, "bold"), bg="skyblue").place(x=25, y=420)
Label(win, text="Pressure:", font=("Times New Roman", 14, "bold"), bg="skyblue").place(x=25, y=460)

win.mainloop()
