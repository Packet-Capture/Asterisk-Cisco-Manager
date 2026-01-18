import os
import xml.etree.ElementTree as ET
from xml.dom import minidom

class ConfigGenerator:
    def __init__(self, output_dir):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def generate_config(self, mac_address, extension, server_ip, firmware_load):
        """
        Generates a SEP<MAC>.cnf.xml file for a Cisco 79xx phone.
        """
        # Clean MAC address (remove colons/dots, uppercase)
        clean_mac = mac_address.replace(":", "").replace(".", "").upper()
        filename = f"SEP{clean_mac}.cnf.xml"
        filepath = os.path.join(self.output_dir, filename)

        # Create XML structure (simplified for example)
        # Note: A real template would be more complex. This configures basic SIP.
        device = ET.Element("device")
        
        devicePool = ET.SubElement(device, "devicePool")
        dateTimeSetting = ET.SubElement(devicePool, "dateTimeSetting")
        dateTemplate = ET.SubElement(dateTimeSetting, "dateTemplate")
        dateTemplate.text = "D/M/Y"
        
        callManagerGroup = ET.SubElement(devicePool, "callManagerGroup")
        members = ET.SubElement(callManagerGroup, "members")
        member = ET.SubElement(members, "member", priority="0")
        callManager = ET.SubElement(member, "callManager")
        ports = ET.SubElement(callManager, "ports")
        sipPort = ET.SubElement(ports, "sipPort")
        sipPort.text = "5060"
        processNodeName = ET.SubElement(callManager, "processNodeName")
        processNodeName.text = server_ip

        sipProfile = ET.SubElement(device, "sipProfile")
        sipProxies = ET.SubElement(sipProfile, "sipProxies")
        backupProxy = ET.SubElement(sipProxies, "backupProxy")
        backupProxy.text = server_ip
        registerWithProxy = ET.SubElement(sipProxies, "registerWithProxy")
        registerWithProxy.text = "true"

        sipLines = ET.SubElement(device, "sipLines")
        line = ET.SubElement(sipLines, "line", button="1")
        featureID = ET.SubElement(line, "featureID")
        featureID.text = "9" # 9 = Line
        featureLabel = ET.SubElement(line, "featureLabel")
        featureLabel.text = f"Ext {extension}"
        name = ET.SubElement(line, "name")
        name.text = extension
        displayName = ET.SubElement(line, "displayName")
        displayName.text = f"User {extension}"
        contact = ET.SubElement(line, "contact")
        contact.text = extension
        authName = ET.SubElement(line, "authName")
        authName.text = extension
        authPassword = ET.SubElement(line, "authPassword")
        authPassword.text = "password" # Default/Placeholder

        loadInformation = ET.SubElement(device, "loadInformation")
        loadInformation.text = firmware_load

        # Write to file with pretty printing
        xml_str = minidom.parseString(ET.tostring(device)).toprettyxml(indent="   ")
        with open(filepath, "w") as f:
            f.write(xml_str)
        
        return filepath
