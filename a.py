from urllib.request import urlopen
from urllib.parse import urlencode
import json

p = input("Prompt: Hyper-realistic BMW M5 performing an aggressive drift in the center of a neon-lit city street, massive tire smoke clouds, sparks flying from the wheels, burning rubber on asphalt, cinematic motion blur, crowds of people on both sides screaming, cheering, filming with phones, dramatic urban night lights, reflections on wet road, glowing headlights, detailed skyscrapers in background, low-angle action camera shot, intense energy, Hollywood movie scene, ultra-detailed textures, razor-sharp focus, realistic shadows, HDR, photorealistic, blockbuster action sequence, 4K, 8K quality
")
u = "https://gold-newt-367030.hostingersite.com/nano.php?" + urlencode({"key":"USAGIWK","prompt":p})

print(json.dumps(json.loads(urlopen(u).read()), indent=2))
