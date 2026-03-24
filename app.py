from flask import Flask, render_template, request

app = Flask(__name__)

# ✅ 40 WR Project Records
data = [
    {"id": "WR001", "name": "Project A", "status": "Signed"},
    {"id": "WR002", "name": "Project B", "status": "Pending"},
    {"id": "WR003", "name": "Project C", "status": "Signed"},
    {"id": "WR004", "name": "Project D", "status": "Pending"},
    {"id": "WR005", "name": "Project E", "status": "Signed"},
    {"id": "WR006", "name": "Project F", "status": "Pending"},
    {"id": "WR007", "name": "Project G", "status": "Signed"},
    {"id": "WR008", "name": "Project H", "status": "Pending"},
    {"id": "WR009", "name": "Project I", "status": "Signed"},
    {"id": "WR010", "name": "Project J", "status": "Pending"},

    {"id": "WR011", "name": "Project K", "status": "Signed"},
    {"id": "WR012", "name": "Project L", "status": "Pending"},
    {"id": "WR013", "name": "Project M", "status": "Signed"},
    {"id": "WR014", "name": "Project N", "status": "Pending"},
    {"id": "WR015", "name": "Project O", "status": "Signed"},
    {"id": "WR016", "name": "Project P", "status": "Pending"},
    {"id": "WR017", "name": "Project Q", "status": "Signed"},
    {"id": "WR018", "name": "Project R", "status": "Pending"},
    {"id": "WR019", "name": "Project S", "status": "Signed"},
    {"id": "WR020", "name": "Project T", "status": "Pending"},

    {"id": "WR021", "name": "Project U", "status": "Signed"},
    {"id": "WR022", "name": "Project V", "status": "Pending"},
    {"id": "WR023", "name": "Project W", "status": "Signed"},
    {"id": "WR024", "name": "Project X", "status": "Pending"},
    {"id": "WR025", "name": "Project Y", "status": "Signed"},
    {"id": "WR026", "name": "Project Z", "status": "Pending"},
    {"id": "WR027", "name": "Project AA", "status": "Signed"},
    {"id": "WR028", "name": "Project AB", "status": "Pending"},
    {"id": "WR029", "name": "Project AC", "status": "Signed"},
    {"id": "WR030", "name": "Project AD", "status": "Pending"},

    {"id": "WR031", "name": "Project AE", "status": "Signed"},
    {"id": "WR032", "name": "Project AF", "status": "Pending"},
    {"id": "WR033", "name": "Project AG", "status": "Signed"},
    {"id": "WR034", "name": "Project AH", "status": "Pending"},
    {"id": "WR035", "name": "Project AI", "status": "Signed"},
    {"id": "WR036", "name": "Project AJ", "status": "Pending"},
    {"id": "WR037", "name": "Project AK", "status": "Signed"},
    {"id": "WR038", "name": "Project AL", "status": "Pending"},
    {"id": "WR039", "name": "Project AM", "status": "Signed"},
    {"id": "WR040", "name": "Project AN", "status": "Pending"},
]

@app.route("/")
def home():
    filter_status = request.args.get("status")

    if filter_status and filter_status != "All":
        filtered_data = [d for d in data if d["status"] == filter_status]
    else:
        filtered_data = data

    return render_template("index.html", data=filtered_data)

if __name__ == "__main__":
    app.run(debug=True)