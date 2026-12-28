import xml.etree.ElementTree as ET

movies = ET.Element("Movies") #instanca root elementa

m1 = ET.Element("Movie")
movies.append(m1)
movieName = ET.SubElement(m1,"Name")
movieName.text = "Dead Poets Society"
movieYear = ET.SubElement(m1,"Year")
movieYear.text = "1989"
movieGenre = ET.SubElement(m1,"Genre")
movieGenre.text = "Drama"

m2 = ET.Element("Movie")
movies.append(m2)
movieName = ET.SubElement(m2,"Name")
movieName.text = "Interstellar"
movieYear = ET.SubElement(m2,"Year")
movieYear.text = "2014"
movieGenre = ET.SubElement(m2,"Genre")
movieGenre.text = "SF"

m3 = ET.Element("Movie")
movies.append(m3)
movieName = ET.SubElement(m3,"Name")
movieName.text = "E.T. the Extra-Terrestrial"
movieYear = ET.SubElement(m3,"Year")
movieYear.text = "1982"
movieGenre = ET.SubElement(m3 ,"Genre")
movieGenre.text = "SF"

xml_data = ET.tostring(movies)
print(xml_data)

