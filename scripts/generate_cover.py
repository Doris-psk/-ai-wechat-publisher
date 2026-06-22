#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI WeChat Publisher - Cover Image Generator
Multi-template cover image generator for WeChat articles.
Usage: python generate_cover.py --title "Article Title" --template tech
"""

import argparse
import random
from PIL import Image, ImageDraw, ImageFont
import os

FONT_DIR = "C:/Windows/Fonts"

def get_font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

def generate_tech(title, subtitle, output):
    """Tech style - blue/purple gradient, modern"""
    w, h = 1200, 510
    img = Image.new('RGB', (w, h), '#0f172a')
    draw = ImageDraw.Draw(img)
    for y in range(h):
        r = int(15 + (30-15)*y/h); g = int(23 + (45-23)*y/h); b = int(42 + (70-42)*y/h)
        draw.line([(0,y),(w,y)], fill=(r,g,b))
    draw.ellipse([(-80,-60),(200,230)], fill='#1e293b')
    draw.ellipse([(850,150),(1400,600)], fill='#1a2d4a')
    ft = get_font('msyhbd.ttc', 62); fs = get_font('msyh.ttc', 28); fg = get_font('msyh.ttc', 22)
    draw.text((60,130), title, fill='white', font=ft)
    draw.text((60,310), subtitle, fill='#94a3b8', font=fs)
    random.seed(42)
    for _ in range(20):
        dx = random.randint(750,1180); dy = random.randint(50,460); s = random.randint(2,4)
        draw.ellipse([dx,dy,dx+s,dy+s], fill='#3b82f6')
    img.save(output, 'PNG')

def generate_warm(title, subtitle, output):
    """Warm style - orange/amber, cozy"""
    w, h = 1200, 510
    img = Image.new('RGB', (w, h), '#fef3c7')
    draw = ImageDraw.Draw(img)
    for y in range(h):
        r = int(254-(20*y/h)); g = int(243-(30*y/h)); b = int(199-(40*y/h))
        draw.line([(0,y),(w,y)], fill=(r,g,b))
    draw.ellipse([(-50,-40),(160,180)], fill='#fde68a')
    draw.ellipse([(880,160),(1320,540)], fill='#fbbf24')
    ft = get_font('msyhbd.ttc', 62); fs = get_font('msyh.ttc', 28)
    draw.text((60,130), title, fill='#92400e', font=ft)
    draw.text((60,310), subtitle, fill='#78716c', font=fs)
    random.seed(42)
    for _ in range(15):
        dx = random.randint(750,1180); dy = random.randint(50,460); s = random.randint(3,6)
        draw.ellipse([dx,dy,dx+s,dy+s], fill='#fbbf24')
    img.save(output, 'PNG')

def generate_business(title, subtitle, output):
    """Business style - deep blue, professional"""
    w, h = 1200, 510
    img = Image.new('RGB', (w, h), '#0c1a2d')
    draw = ImageDraw.Draw(img)
    for y in range(h):
        r = int(12+(22-12)*y/h); g = int(26+(38-26)*y/h); b = int(45+(58-45)*y/h)
        draw.line([(0,y),(w,y)], fill=(r,g,b))
    draw.ellipse([(-60,-50),(180,200)], fill='#162240')
    draw.ellipse([(880,180),(1350,550)], fill='#0f2847')
    ft = get_font('msyhbd.ttc', 58); fs = get_font('msyh.ttc', 28)
    draw.text((60,140), title, fill='white', font=ft)
    draw.text((60,320), subtitle, fill='#94a3b8', font=fs)
    # Accent line
    draw.rectangle([60,280,200,284], fill='#2563eb')
    random.seed(42)
    for _ in range(25):
        dx = random.randint(750,1180); dy = random.randint(50,460); s = random.randint(1,3)
        draw.ellipse([dx,dy,dx+s,dy+s], fill='#1e40af')
    img.save(output, 'PNG')

def generate_purple(title, subtitle, output):
    """Purple dream style - creative"""
    w, h = 1200, 510
    img = Image.new('RGB', (w, h), '#1a1a2e')
    draw = ImageDraw.Draw(img)
    for y in range(h):
        r = int(26+(40-26)*y/h); g = int(26+(35-26)*y/h); b = int(46+(60-46)*y/h)
        draw.line([(0,y),(w,y)], fill=(r,g,b))
    draw.ellipse([(-60,-50),(180,200)], fill='#16213e')
    draw.ellipse([(820,180),(1350,580)], fill='#0f3460')
    ft = get_font('msyhbd.ttc', 60); fs = get_font('msyh.ttc', 28)
    draw.text((60,140), title, fill='white', font=ft)
    draw.text((60,320), subtitle, fill='#a29bfe', font=fs)
    random.seed(42)
    for _ in range(20):
        dx = random.randint(750,1180); dy = random.randint(50,460); s = random.randint(2,4)
        draw.ellipse([dx,dy,dx+s,dy+s], fill='#6c5ce7')
    img.save(output, 'PNG')

TEMPLATES = {
    'tech': {'fn': generate_tech, 'desc': 'Blue/purple tech style'},
    'warm': {'fn': generate_warm, 'desc': 'Warm orange/amber style'},
    'business': {'fn': generate_business, 'desc': 'Deep blue professional style'},
    'purple': {'fn': generate_purple, 'desc': 'Creative purple dream style'},
}

def main():
    parser = argparse.ArgumentParser(description='Generate WeChat cover image')
    parser.add_argument('--title', required=True, help='Article title')
    parser.add_argument('--subtitle', default='', help='Subtitle text')
    parser.add_argument('--template', default='tech', choices=list(TEMPLATES.keys()),
                        help='Cover template style')
    parser.add_argument('--output', default='cover.png', help='Output file path')
    args = parser.parse_args()
    TEMPLATES[args.template]['fn'](args.title, args.subtitle, args.output)
    print(f'Cover saved: {args.output} ({TEMPLATES[args.template]["desc"]})')

if __name__ == '__main__':
    main()
