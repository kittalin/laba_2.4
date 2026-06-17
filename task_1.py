
def biteToInt(bytesData):
    result = 0
    for i in range(len(bytesData)):
        result = result + (bytesData[i] << (i * 8))
    return result


with open('resource/data.bin', 'rb') as file:
    signature = file.read(4)

    if signature == b'DATA':
        versionBytes = file.read(2)
        version = biteToInt(versionBytes)

        countBytes = file.read(4)
        count = biteToInt(countBytes)

        tempList = []
        activeFlags = 0
        
        for i in range(count):
            record = file.read(15)
            
            if len(record) < 15:
                break
            
            timestampBytes = record[0:8]
            timestamp = biteToInt(timestampBytes)
            
            idBytes = record[8:12]
            sensor_id = biteToInt(idBytes)
            
            tempBytes = record[12:14]
            tempRaw = biteToInt(tempBytes)
            
            if tempRaw >= 32768:
                tempRaw = tempRaw - 65536
            
            temp_c = tempRaw / 100.0
            
            flag = record[14]
            
            tempList.append(temp_c)
            
            if flag != 0:
                activeFlags = activeFlags + 1
        
        if len(tempList) > 0:
            avgTemp = sum(tempList) / len(tempList)
            print("Средняя температура:", avgTemp)
            print("Активных флагов:", activeFlags)