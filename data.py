class ResponseMessages:
    USER_ALREADY_EXISTS = "User already exists"
    REQUIRED_FIELDS = "Email, password and name are required fields"
    INVALID_CREDENTIALS = "email or password are incorrect"
    AUTH_REQUIRED = "You should be authorised"
    INGREDIENTS_REQUIRED = "Ingredient ids must be provided"


class TestData:
    PASSWORD = "TestPassword123"
    UPDATED_PASSWORD = "UpdatedPassword456"
    NAME = "Test User"
    UPDATED_NAME = "Updated User"

    INVALID_INGREDIENT_HASH = "invalid_hash"
