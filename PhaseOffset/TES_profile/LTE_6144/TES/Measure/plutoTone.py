
import adi
import numpy as np
import sys
import iio


def TurnON(carrFreq, toneFreq):
#  if 0:
    # User configurable
    TXLO = int(carrFreq)
    TXBW = 40000000
    TXFS = 30000000
    RXLO = TXLO
    RXBW = TXBW
    RXFS = TXFS
    TONE_PHASE = 1
    TX_TONE_FREQ = int(toneFreq)
    if (toneFreq < 0):
        TX_TONE_FREQ = -toneFreq
        TONE_PHASE = -1

    ctx = iio.Context('ip:192.168.2.1')

    ctrl = ctx.find_device("ad9361-phy")
    txdac = ctx.find_device("cf-ad9361-dds-core-lpc")
    rxadc = ctx.find_device("cf-ad9361-lpc")

    # Configure transceiver settings
    rxLO = ctrl.find_channel("altvoltage0", True)
    rxLO.attrs["frequency"].value = str(int(RXLO))
    txLO = ctrl.find_channel("altvoltage1", True)
    txLO.attrs["frequency"].value = str(int(TXLO))

    tx = ctrl.find_channel("voltage0",True)
    tx.attrs["rf_bandwidth"].value = str(int(RXBW))
    tx.attrs["sampling_frequency"].value = str(int(RXFS))
    tx.attrs['hardwaregain'].value = '-10'

    rx = ctrl.find_channel("voltage0")
    rx.attrs["rf_bandwidth"].value = str(int(TXBW))
    rx.attrs["sampling_frequency"].value = str(int(TXFS))
    rx.attrs['gain_control_mode'].value = 'slow_attack'

    # Enable all IQ channels
    v0 = rxadc.find_channel("voltage0")
    v1 = rxadc.find_channel("voltage1")
    v0.enabled = True
    v1.enabled = True

    # Create buffer for RX data
    rxbuf = iio.Buffer(rxadc, 2**15, False)

    # Enable single tone DDS



    dds0 = txdac.find_channel('altvoltage0',True)
    dds2 = txdac.find_channel('altvoltage2',True)
    dds0.attrs['raw'].value = str(1)
    dds0.attrs['frequency'].value = str(TX_TONE_FREQ)
    dds0.attrs['scale'].value = str(0.9)
    dds0.attrs['phase'].value = str(90000)
    dds2.attrs['raw'].value = str(1)
    dds2.attrs['frequency'].value = str(TX_TONE_FREQ)
    dds2.attrs['scale'].value = str(0.9 * TONE_PHASE)
    dds2.attrs['phase'].value = str(0)

    # Collect data
#    reals = np.array([])
#    imags = np.array([])

 #   for i in range(10):
 #   rxbuf.refill()
 #   data = rxbuf.read()
 #   x = np.frombuffer(data,dtype=np.int16)
 #   reals = np.append(reals,x[::2])
 #   imags = np.append(imags,x[1::2])
def TurnOFF(carrFreq, toneFreq):
    TXLO = int(carrFreq)
    TXBW = 40000000
    TXFS = 30000000
    RXLO = TXLO
    RXBW = TXBW
    RXFS = TXFS

    ctx = iio.Context('ip:192.168.2.1')

    ctrl = ctx.find_device("ad9361-phy")
    txdac = ctx.find_device("cf-ad9361-dds-core-lpc")
    rxadc = ctx.find_device("cf-ad9361-lpc")

    tx = ctrl.find_channel("voltage0",True)
    tx.attrs['hardwaregain'].value = '-60'

    # Enable single tone DDS
    dds0 = txdac.find_channel('altvoltage0',True)
    dds2 = txdac.find_channel('altvoltage2',True)
    dds0.attrs['raw'].value = str(1)
    dds0.attrs['frequency'].value = str(0)
    dds0.attrs['scale'].value = str(0)
    dds0.attrs['phase'].value = str(90000)
    dds2.attrs['raw'].value = str(1)
    dds2.attrs['frequency'].value = str(0)
    dds2.attrs['scale'].value = str(0)
    dds2.attrs['phase'].value = str(0)

#TurnOFF(3e9, 0)
TurnON(3e9, 4000000)