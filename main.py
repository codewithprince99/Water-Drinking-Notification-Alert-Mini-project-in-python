import time 
from plyer import notification

def water_drinking():
    while True :
        notification.notify(
        title="water  remainder for prince",
        message="Hey prince please drink water",
        timeout=5
        )
        time.sleep(5) 

water_drinking()        
