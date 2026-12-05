
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Create a password confirmation form
html = """
<html>
<head>
<title>Password Confirmation Test</title>
<style>
body {
    font-family: Arial;
    margin: 50px;
}
input, button {
    padding: 10px;
    margin: 10px;
}
</style>
</head>
<body>

<h2>Password Confirmation Form</h2>

<label>Password:</label><br>
<input type="password" id="password"><br>

<label>Confirm Password:</label><br>
<input type="password" id="confirmPassword"><br>

<button onclick="checkPassword()">Submit</button>

<p id="message"></p>

<script>
function checkPassword() {
    let p = document.getElementById("password").value;
    let c = document.getElementById("confirmPassword").value;

    if (p === c) {
        document.getElementById("message").innerText =
        "Password matched successfully!";
    } else {
        document.getElementById("message").innerText =
        "Error: Passwords do not match!";
    }
}
</script>

</body>
</html>
"""

driver.get("data:text/html;charset=utf-8," + html)

time.sleep(2)

# Enter different passwords
driver.find_element(By.ID, "password").send_keys("Sadia123")
driver.find_element(By.ID, "confirmPassword").send_keys("Sadia456")

# Click Submit
driver.find_element(By.TAG_NAME, "button").click()

time.sleep(2)

# Read browser error message
message = driver.find_element(By.ID, "message").text

print("Task 21: Password Confirmation")
print("Browser Message:", message)

time.sleep(30)
driver.quit()
