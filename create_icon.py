"""
Create a professional icon for Gemy AI Assistant
"""
from PIL import Image, ImageDraw, ImageFont
import os

def create_gemy_icon():
    """Create a modern AI assistant icon"""
    
    # Create image with gradient background
    size = 256
    img = Image.new('RGB', (size, size), color='white')
    draw = ImageDraw.Draw(img)
    
    # Create gradient background (blue to purple)
    for y in range(size):
        # Calculate color for this row
        ratio = y / size
        r = int(26 + (157 - 26) * ratio)      # 1a to 9d
        g = int(26 + (78 - 26) * ratio)       # 1a to 4e
        b = int(46 + (221 - 46) * ratio)      # 2e to dd
        
        draw.rectangle([(0, y), (size, y+1)], fill=(r, g, b))
    
    # Draw robot/AI symbol
    # Head circle
    head_center = (size // 2, size // 2 - 10)
    head_radius = 60
    draw.ellipse([
        head_center[0] - head_radius,
        head_center[1] - head_radius,
        head_center[0] + head_radius,
        head_center[1] + head_radius
    ], fill='white', outline='#00d4ff', width=4)
    
    # Eyes
    eye_y = head_center[1] - 10
    left_eye = (head_center[0] - 25, eye_y)
    right_eye = (head_center[0] + 25, eye_y)
    eye_radius = 8
    
    for eye in [left_eye, right_eye]:
        draw.ellipse([
            eye[0] - eye_radius,
            eye[1] - eye_radius,
            eye[0] + eye_radius,
            eye[1] + eye_radius
        ], fill='#00d4ff')
    
    # Smile
    smile_box = [
        head_center[0] - 30,
        head_center[1] + 5,
        head_center[0] + 30,
        head_center[1] + 35
    ]
    draw.arc(smile_box, start=0, end=180, fill='#00d4ff', width=4)
    
    # Antenna
    antenna_x = head_center[0]
    antenna_top = head_center[1] - head_radius - 20
    antenna_bottom = head_center[1] - head_radius
    draw.line([
        (antenna_x, antenna_bottom),
        (antenna_x, antenna_top)
    ], fill='#00d4ff', width=3)
    
    # Antenna ball
    ball_radius = 6
    draw.ellipse([
        antenna_x - ball_radius,
        antenna_top - ball_radius,
        antenna_x + ball_radius,
        antenna_top + ball_radius
    ], fill='#00ff88', outline='#00d4ff', width=2)
    
    # Microphone symbol (bottom)
    mic_center = (size // 2, size - 40)
    mic_width = 20
    mic_height = 30
    
    # Mic body
    draw.rounded_rectangle([
        mic_center[0] - mic_width // 2,
        mic_center[1] - mic_height,
        mic_center[0] + mic_width // 2,
        mic_center[1]
    ], radius=10, fill='white', outline='#00ff88', width=3)
    
    # Mic stand
    draw.line([
        (mic_center[0], mic_center[1]),
        (mic_center[0], mic_center[1] + 15)
    ], fill='#00ff88', width=3)
    
    # Mic base
    draw.line([
        (mic_center[0] - 15, mic_center[1] + 15),
        (mic_center[0] + 15, mic_center[1] + 15)
    ], fill='#00ff88', width=3)
    
    # Save as ICO with multiple sizes
    icon_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    img.save('gemy_icon.ico', format='ICO', sizes=icon_sizes)
    
    # Also save as PNG for preview
    img.save('gemy_icon.png', format='PNG')
    
    print("✅ Icon created successfully!")
    print("📁 Files created:")
    print("   - gemy_icon.ico (for EXE)")
    print("   - gemy_icon.png (preview)")
    
    return True

if __name__ == "__main__":
    try:
        create_gemy_icon()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nTrying simpler version...")
        
        # Fallback: Create simple colored icon
        size = 256
        img = Image.new('RGB', (size, size), color='#1a1a2e')
        draw = ImageDraw.Draw(img)
        
        # Simple circle with G
        draw.ellipse([20, 20, 236, 236], fill='#00d4ff')
        
        try:
            # Try to add text
            font = ImageFont.truetype("arial.ttf", 120)
        except:
            font = ImageFont.load_default()
        
        # Draw G
        text = "G"
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (size - text_width) // 2
        y = (size - text_height) // 2 - 10
        
        draw.text((x, y), text, fill='white', font=font)
        
        # Save
        icon_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
        img.save('gemy_icon.ico', format='ICO', sizes=icon_sizes)
        img.save('gemy_icon.png', format='PNG')
        
        print("✅ Simple icon created successfully!")
