import requests, json
import tkinter as tk

root = tk.Tk()
root.title("The Movie Database")
root.geometry("500x500")

label_movie =tk.Label(root,text="Movie ID")
label_movie.pack(pady=(15,5))
entry_movie = tk.Entry(root, width=25)
entry_movie.pack()

show_variable = tk.StringVar()
show_area = tk.Label(
    root,
    textvariable=show_variable,
    font=("Helvetica", 15),
    bg="lightyellow",
    wraplength=300,
    justify="left")
show_area.pack(padx=10, pady=20, fill="both", expand=True)

api_key = "b5ed8e605ca0d100b082cb3b18807d70"
#url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}"
#response = requests.get(url)

def print_movie():
    movie_id = entry_movie.get()
    print ("Movie ID = ", movie_id)
    print ("-"*30)

button_print = tk.Button(root, text="Print", command=print_movie)
button_print.pack(pady=15)

def print_revenue():
    movie_id = entry_movie.get()
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}"
    responese = requests.get(url)
    data = responese.json()
    revenue_value = data.get("revenue")
    print('Revenue = ', revenue_value)
    print("-"*30)
    show_variable.set(revenue_value)

button_revenue = tk.Button(root, text="Revenue", command=print_revenue)
button_revenue.pack(pady=15)



























#print (response)
#data = response.json()
#trial = data.get("adult")
#print(trial)

root.mainloop()