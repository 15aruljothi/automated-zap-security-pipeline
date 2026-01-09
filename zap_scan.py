from zapv2 import ZAPv2
import time

zap = ZAPv2()

target = 'http://localhost:8080'
zap.urlopen(target)
time.sleep(5)

print("Starting spider scan...")
zap.spider.scan(target)
time.sleep(10)

print("Starting active scan...")
zap.ascan.scan(target)
time.sleep(20)

alerts = zap.core.alerts()
print("Alerts found:")
print(alerts)