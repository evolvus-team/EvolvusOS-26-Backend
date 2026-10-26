import requests
from PIL import Image
import io
import scratchattach as sa #For the sa.get_user

def getPfp(username, quality):
    if sa.does_exist(username):
        try:
            qual = int(quality)
            user = sa.get_user(username)
            url = user.icon_url
            response = requests.get(url)
            img_bytes = io.BytesIO(response.content)

            img = Image.open(img_bytes).convert("RGB")
            img = img.resize((qual, qual), Image.LANCZOS)

            pixels = []

            for y in range(qual):
                for x in range(qual):
                    r, g, b = img.getpixel((x, y))
                    pixels.append(f"{r:02X}{g:02X}{b:02X}")

            print("Successfully fetched pfp for " + user + " with quality " + qual)
            return "".join(pixels)
        
        except Exception as e:
            return str(e)
    else:
        print("Failed to fetch pfp for " + username + " with quality " + quality + " because the user does not exist.")
        return ""
