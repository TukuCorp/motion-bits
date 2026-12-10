from PIL import Image
import os
here = os.path.dirname(os.path.abspath(__file__))
a = Image.open(os.path.join(here, "flowmusic_terms_pricing.png")).convert("RGB")
b = Image.open(os.path.join(here, "flowmusic_terms_faq.png")).convert("RGB")
w = max(a.width, b.width)
out = Image.new("RGB", (w, a.height + b.height), (0, 0, 0))
out.paste(a, (0, 0)); out.paste(b, (0, a.height))
out.save(os.path.join(here, "flowmusic_terms.png"))
print("stitched", out.size)
