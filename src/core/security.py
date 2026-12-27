from pwdlib import PasswordHash


context = PasswordHash.recommended()


async def hash(password):
    return context.hash(password)

async def verify_password(password,hashed_password):
    return context.verify(password,hashed_password)