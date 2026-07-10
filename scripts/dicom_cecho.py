# DICOM C-ECHO example using pynetdicom
# WARNING: Run only in an isolated lab with your PACS (Orthanc) configured.

from pynetdicom import AE, debug_logger
from pynetdicom.sop_class import Verification

# debug_logger()  # uncomment to enable network debug logs

AE_TITLE = 'SCU'
ORTHANC_HOST = '10.10.20.20'
ORTHANC_PORT = 4242

if __name__ == '__main__':
    ae = AE(ae_title=AE_TITLE)
    assoc = ae.associate(ORTHANC_HOST, ORTHANC_PORT)
    if assoc.is_established:
        print('Association established — sending C-ECHO')
        status = assoc.send_c_echo()
        print('C-ECHO status:', status)
        assoc.release()
    else:
        print('Failed to associate — check network and Orthanc AET/permissions')
