from flask import Flask, request

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return """
    <!DOCTYPE html>6
    <html>
    <head>
      <title>Contact Us</title>

      <style>

        body {
          margin: 0;
          font-family: Arial, sans-serif;
          background: linear-gradient(to bottom, #e9eff4, #dfe7ec);
        }

        .container {
          text-align: center;
          padding: 40px 20px;
        }

        h1 {
          margin-bottom: 10px;
          color: #1f2d3d;
        }

        .subtitle {
          color: #6c757d;
          margin-bottom: 40px;
        }

        .card {
          background: #f7f9fb;
          border-radius: 15px;
          padding: 30px;
          max-width: 900px;
          margin: auto;
          box-shadow: 0 10px 25px rgba(0,0,0,0.1);
          display: flex;
          gap: 30px;
        }

        .left, .right {
          flex: 1;
        }

        .left {
          text-align: left;
        }

        .info-box {
          display: flex;
          align-items: flex-start;
          margin-bottom: 20px;
        }

        .icon {
          width: 40px;
          height: 40px;
          border-radius: 10px;
          display: flex;
          align-items: center;
          justify-content: center;
          margin-right: 10px;
          font-size: 18px;
        }

        .green {
          background: #d4edda;
          color: #28a745;
        }

        .blue {
          background: #dbeafe;
          color: #2563eb;
        }

        .promo {
          background: #0a8f3c;
          color: white;
          padding: 20px;
          border-radius: 12px;
          margin-top: 30px;
        }

        label {
          display: block;
          text-align: left;
          margin-top: 15px;
          margin-bottom: 5px;
        }

        input, textarea {
          width: 100%;
          padding: 12px;
          border-radius: 8px;
          border: 1px solid #ccc;
        }

        textarea {
          height: 120px;
        }

        .btn {
          margin-top: 20px;
          width: 100%;
          padding: 12px;
          background: #0a8f3c;
          color: white;
          border: none;
          border-radius: 8px;
          cursor: pointer;
        }

      </style>

    </head>

    <body>

    <div class="container">

      <h1>Contact Us</h1>

      <p class="subtitle">
        Have questions about exporting your fruits or finding buyers?
      </p>

      <div class="card">

        <!-- Left Side -->
        <div class="left">

          <h2>Get in Touch</h2>

          <div class="info-box">
            <div class="icon green">✉️</div>

            <div>
              <strong>Email</strong><br>
              support@agroconnect.global
            </div>
          </div>

          <div class="info-box">
            <div class="icon blue">💬</div>

            <div>
              <strong>Live Chat</strong><br>
              Available 24/7
            </div>
          </div>

          <div class="promo">
            <h3>Grow Your Business</h3>

            <p>
              Join thousands of farmers exporting worldwide.
            </p>
          </div>

        </div>

        <!-- Right Side -->
        <div class="right">

          <form action="/submit" method="POST">

            <label>Full Name</label>
            <input type="text" name="fullname" placeholder="Ayush">

            <label>Email Address</label>
            <input type="email" name="email" placeholder="ayush@gmail.com">

            <label>Message</label>
            <textarea name="message" placeholder="How can we help you?"></textarea>

            <button class="btn">Send Message</button>

          </form>

        </div>

      </div>

    </div>

    </body>
    </html>
    """


# Form Submit
@app.route("/submit", methods=["POST"])
def submit():

    fullname = request.form["fullname"]
    email = request.form["email"]
    message = request.form["message"]

    # Save data in file
    with open("data.txt", "a") as file:

        file.write(f"Name: {fullname}\n")
        file.write(f"Email: {email}\n")
        file.write(f"Message: {message}\n")
        file.write("---------------------\n")

    return f"""
    <h1>Data Saved Successfully</h1>

    <p>Name: {fullname}</p>
    <p>Email: {email}</p>
    <p>Message: {message}</p>

    <a href="/">Go Back</a>
    """
 


# Run App
if __name__ == "__main__":
    app.run(debug=True)