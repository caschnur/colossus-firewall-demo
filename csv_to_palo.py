import pandas as pd

# Sample CSV: src_zone,dst_zone,src_ip,dst_ip,service,action
df = pd.read_csv('rules.csv')
xml_rules = []

for _, row in df.iterrows():
    rule = f"""
    <entry name="{row['src_ip']}-to-{row['dst_ip']}">
      <from><member>{row['src_zone']}</member></from>
      <to><member>{row['dst_zone']}</member></to>
      <source><member>{row['src_ip']}</member></source>
      <destination><member>{row['dst_ip']}</member></destination>
      <service><member>{row['service']}</member></service>
      <application><member>any</member></application>
      <action>{row['action']}</action>
      <log-setting>forward-to-splunk</log-setting>
    </entry>"""
    xml_rules.append(rule.strip())

print("<policies>" + "".join(xml_rules) + "</policies>")
