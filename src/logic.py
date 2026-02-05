import requests
from bs4 import BeautifulSoup
import sys
import json

def fetch_blood_inventory():
    """Fetch blood inventory data from blood.org.tw"""
    url = "https://www.blood.org.tw/Internet/main/index.aspx"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        inventory_group = soup.find(class_='InventoryGroup')
        if not inventory_group:
            return {"error": "Could not find inventory data on the page."}
            
        update_time = inventory_group.find(class_='date').text.strip() if inventory_group.find(class_='date') else "Unknown"
        
        results = []
        centers = inventory_group.find_all(class_='item')
        for center in centers:
            center_name = center.find(class_='titleBar').text.strip()
            
            blood_types = center.find_all('li')
            stock_info = {}
            for bt in blood_types:
                text_div = bt.find(class_='text')
                icon_img = bt.find('img')
                if text_div and icon_img:
                    blood_type = text_div.text.strip()
                    status = icon_img.get('alt', 'Unknown').strip()
                    stock_info[blood_type] = status
            
            if stock_info:
                results.append({
                    "center": center_name,
                    "inventory": stock_info
                })
        
        return {
            "update_time": update_time,
            "centers": results
        }
    except Exception as e:
        return {"error": str(e)}

def fetch_latest_news():
    """Fetch latest news from blood.org.tw"""
    url = "https://www.blood.org.tw/Internet/main/index.aspx"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        news_list = soup.find(class_='NewsList')
        if not news_list:
            return {"error": "Could not find news list on the page."}
            
        items = news_list.find_all('li')
        news = []
        for item in items:
            date = item.find(class_='date').text.strip() if item.find(class_='date') else ""
            title_a = item.find('a')
            title = title_a.text.strip() if title_a else ""
            link = title_a.get('href', '') if title_a else ""
            if not link.startswith('http'):
                link = "https://www.blood.org.tw" + link
            
            news.append({
                "date": date,
                "title": title,
                "link": link
            })
            
        return news
    except Exception as e:
        return {"error": str(e)}
