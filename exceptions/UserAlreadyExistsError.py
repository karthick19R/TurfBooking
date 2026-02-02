class UserAlreadyExistsError(Exception):
    def __init__(self, message="User already exists", original_error=None):
        super().__init__(message)
        self.original_error = original_error
