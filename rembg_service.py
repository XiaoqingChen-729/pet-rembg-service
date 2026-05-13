from flask import Flask, request, send_file
from rembg import remove
from PIL import Image
import io

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health():
    return {'status': 'ok'}

@app.route('/remove-bg', methods=['POST'])
def remove_bg():
    if 'image' not in request.files:
        return {'error': 'No image uploaded'}, 400

    file = request.files['image']
    input_image = Image.open(file.stream).convert('RGBA')

    # 抠图，返回透明背景 PNG
    output = remove(input_image)

    # 合成纯黑色背景
    black_bg = Image.new('RGBA', output.size, (0, 0, 0, 255))
    black_bg.paste(output, mask=output.split()[3])
    result = black_bg.convert('RGB')

    buf = io.BytesIO()
    result.save(buf, format='JPEG', quality=95)
    buf.seek(0)
    return send_file(buf, mimetype='image/jpeg')

if __name__ == '__main__':
    print('rembg service starting on port 5001...')
    app.run(host='0.0.0.0', port=5001)
