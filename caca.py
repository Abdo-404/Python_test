import serial.tools.list_ports
import serial
import time
ports=serial.tools.list_ports.comports()
for one in ports:
    portlist=one
    print(one)
com=input('com=')
x=serial.Serial('COM'+str(com),115200,timeout=5)
time.sleep(2)

while True:
    a=input('write=')
    x.write(a.encode('ascii'))
    print(x.readline().decode('utf'))

#while 1:    print(x.readline().decode('ascii'))    a=input('write=')   x.write(a.encode('utf-8'))
