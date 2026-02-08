

def test_login(playwright):
    request = playwright.request.new_context(
        extra_http_headers={
            "Accept": "application/json",
            "Content-Type": "application/json"
        }
    )
    response = request.post("https://beta6.trackofy.com/trackofy_api/token.php", data={
        "username": "tarun_01","password": "Tarun@123"})
    assert response.status == 200
    json_response = response.json()
    assert "token" in json_response
    token = json_response["token"]
    message = json_response["message"]
    print(f"\nReceived message: {message}")
    print(f"\nReceived token: {token}")
    request.dispose()