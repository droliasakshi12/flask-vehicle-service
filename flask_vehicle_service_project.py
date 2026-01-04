from flask import Flask , jsonify , render_template_string

app = Flask(__name__)

service_data=[
    {
        "customer_id":1,
        "customer_name":"raj patel",
        "bike_model":"Honda activa",
        "Service_type":"oil change",
        "status":"complete",
        "bill_amount":800

    },
    {
        "customer_id":2,
        "customer_name":"amit sharma",
        "bike_model":"bajaj pulsar",
        "Service_type":"Break check",
        "status":"pending",
        "bill_amount":1200
    },
    {   "customer_id":3,
        "customer_name":"Priya Mehta",
        "bike_model":"TVS jupiter",
        "Service_type":"Full Service",
        "status":"complete",
        "bill_amount":2500
    }
]


@app.route('/')
def home():
    html_template="""
<!DOCTYPE html>
<html>
<head>
<title> HOME PAGE</title>
</head>
<body>
<div class = "bg-dark">
    <div class ="container text-center mt-5">
    <center>
    <h1 style = 'color:blue'> Welcome To Service Center</h1>
    <h2 style ="color:red"> To Check out our customer service click  below 👇</h2>

    <a href="/services_html" class="btn btn-primary btn-lg">View All Services</a>
    <h2>To view in json format click below </h2>
    
    <a href = "/services" class = "btn btn-secondary" btn-lg"> View in json formate</a>
    <p style = "color:green" class = "lead"> We provide all kind of services for all kind of vehicles !!</p>

    <p>&copy; 2025-Service Center . All rights reserved .</p>
    </div>
    </center>
</body>
</html>

"""
    return render_template_string(html_template)


@app.route('/services_html')
def service():
        aboutus="""
        <!DOCTYPE html>
        <html>
        <head>
        <title> Service List Page  </title>
        </head>
        <body>
        <center>
        <table border='5'>
        <tr>
        <th>Customer ID</th>
        <th>Customer Name</th>
        <th>Model</th>
        <th>Service type</th>
        <th>Status</th>
        <th>Bill Amount</th>
        </tr>
        <h1 style = 'color:blue'>These are the services we offer </h1>
        <tbody>
            {% for record in records %}
            <tr>
            <br><br>
                    <td>{{record.customer_id }}</td>
                    <td>{{record.customer_name }}</td>
                    <td>{{record.bike_model }}</td>
                    <td>{{record.Service_type }}</td>
                    <td>{{record.status }}</td>
                    <td>{{record.bill_amount }}</td>
            </tr>
            {% endfor %}
        </tbody>
        </table>
        
        <div class ="mt-3">
        <a href = '/' class = "btn btn-secondary"> -Back to home </a>
        </div>
        </center>
        </body>
        </html>
        """
        return render_template_string(aboutus,records=service_data) 


@app.route('/services', methods=['GET'])
def get_services():
    return jsonify(service_data)
     
if __name__=='__main__':
    app.run(debug=True)