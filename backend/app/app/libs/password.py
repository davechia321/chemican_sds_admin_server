def satisfy_password_complexity(v: str) -> str:
    if not (  
        any(c.islower() for c in v) and  # at least one lowercase letter  
        any(c.isupper() for c in v) and  # at least one uppercase letter  
        any(c.isdigit() for c in v) and   # at least one digit  
        any(c in '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~' for c in v)  # at least one special character  
    ):  
        raise ValueError('Password must contain at least one lowercase letter, one uppercase letter, one digit, and one special character.')  
    return v 
