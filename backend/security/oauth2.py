# In a real-world scenario, this would integrate with Google/GitHub/Okta
# Here we provide a mock implementation or interfaces

class OAuth2Provider:
    def __init__(self, provider_name):
        self.provider_name = provider_name
    
    def get_login_url(self):
        # Mock URL
        return f"https://mock-oauth-provider.com/login?client_id=deepvision&provider={self.provider_name}"
    
    def exchange_code_for_token(self, code):
        # Mock exchange
        if code == "valid_mock_code":
            return {
                "access_token": "mock_access_token",
                "user_info": {
                    "email": "user@example.com",
                    "name": "Demo User"
                }
            }
        return None
