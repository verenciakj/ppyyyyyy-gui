from PyQt6.QtWidgets import QMessageBox,QWidget,QLineEdit,QLabel,QPushButton,QComboBox,QListWidget,QVBoxLayout,QHBoxLayout

class conversion(QWidget):
    def __init__(self):
        super().__init__()
        self.test()

    def test(self):
        self.setWindowTitle("Length Unit Conversion")
        self.setFixedSize(400,150)
        #main layout
        layout = QVBoxLayout()

        #base layout
        fromlayout = QHBoxLayout()

        #text and first combobox
        self.input = QLineEdit()
        self.input.setPlaceholderText("Insert number . . .")
        self.chose = QComboBox()
        self.chose.addItems(["Kilometer","Hectometer","Decameter","Meter","Decimeter","Centimeter","Milimeter","Inch","Feet","Yard","Mile"])
        fromlayout.addWidget(self.input)
        fromlayout.addWidget(self.chose)

        #top title
        self.label = QLabel("Base Length")

        #layouting 
        layout.addWidget(self.label)
        layout.addLayout(fromlayout)

        #setting the layout
        self.setLayout(layout)

        #second title
        self.write = QLabel("Convert to:")
        layout.addWidget(self.write)

        #second combobox
        self.end = QComboBox()
        self.end.addItems(["Kilometer","Hectometer","Decameter","Meter","Decimeter","Centimeter","Milimeter","Inch","Feet","Yard","Mile"])
        layout.addWidget(self.end)

        #the result button
        self.buttons = QPushButton("Convert")
        self.buttons.clicked.connect(self.buttonss)
        layout.addWidget(self.buttons)
        

    #function for the result button
    def buttonss(self):
        #adding variabel
        text = self.input.text()
        aler = QMessageBox(self)
        aler.setWindowTitle("WARNING")
        aler.setText("Insert A NUMBER")
        
        #making the condition for number only
        if not text.strip().replace('.', '', 1).isdigit():
            aler.exec()
        else :
            self.value = float(text)
            self.hasils()
            
    #working the logic
    def hasils(self):
        #bringing the number variabel
        value = self.value
        #km
        kmhm=value*10
        kmdam=value*100
        kmm=value*1000
        kmdm=value*10000
        kmcm=value*100000
        kmmm=value*1000000
        kmin=value*39370.079
        kmft=value*3280.84
        kmyd=value*1093.613
        kmmi=value*0.621371
        
        kmhm1 = QMessageBox()
        kmhm1.setText(str(kmhm))
        kmdam1 = QMessageBox()
        kmdam1.setText(str(kmdam))
        kmm1 = QMessageBox()
        kmm1.setText(str(kmm))
        kmdm1 = QMessageBox()
        kmdm1.setText(str(kmdm))
        kmcm1 = QMessageBox()
        kmcm1.setText(str(kmcm))
        kmmm1 = QMessageBox()
        kmmm1.setText(str(kmmm))
        kmin1 = QMessageBox()
        kmin1.setText(str(kmin))
        kmft1 = QMessageBox()
        kmft1.setText(str(kmft))
        kmyd1 = QMessageBox()
        kmyd1.setText(str(kmyd))
        kmmi1 = QMessageBox()
        kmmi1.setText(str(kmmi))
        
        #hm
        hmkm = value * 0.1
        hmdam = value * 10
        hmm = value * 100
        hmdm = value * 1000
        hmcm = value * 10000
        hmmm = value * 100000
        hmin = value * 3937.0079
        hmft = value * 328.084
        hmyd = value * 109.3613
        hmmi = value * 0.0621371
        hmkm1 = QMessageBox()
        hmkm1.setText(str(hmkm))
        hmdam1 = QMessageBox()
        hmdam1.setText(str(hmdam))
        hmm1 = QMessageBox()
        hmm1.setText(str(hmm))
        hmdm1 = QMessageBox()
        hmdm1.setText(str(hmdm))
        hmcm1 = QMessageBox()
        hmcm1.setText(str(hmcm))
        hmmm1 = QMessageBox()
        hmmm1.setText(str(hmmm))
        hmin1 = QMessageBox()
        hmin1.setText(str(hmin))
        hmft1 = QMessageBox()
        hmft1.setText(str(hmft))
        hmyd1 = QMessageBox()
        hmyd1.setText(str(hmyd))
        hmmi1 = QMessageBox()
        hmmi1.setText(str(hmmi))
        
        #dam
        damkm = value * 0.01
        damhm = value * 0.1
        damm = value * 10
        damdm = value * 100
        damcm = value * 1000
        damml = value * 10000
        damin = value * 393.70079
        damft = value * 32.8084
        damyd = value * 10.93613
        dammi = value * 0.00621371
        
        damkm1 = QMessageBox()
        damkm1.setText(str(damkm))
        damhm1 = QMessageBox()
        damhm1.setText(str(damhm))
        damm1 = QMessageBox()
        damm1.setText(str(damm))
        damdm1 = QMessageBox()
        damdm1.setText(str(damdm))
        damcm1 = QMessageBox()
        damcm1.setText(str(damcm))
        damml1 = QMessageBox()
        damml1.setText(str(damml))
        damin1 = QMessageBox()
        damin1.setText(str(damin))
        damft1 = QMessageBox()
        damft1.setText(str(damft))
        damyd1 = QMessageBox()
        damyd1.setText(str(damyd))
        dammi1 = QMessageBox()
        dammi1.setText(str(dammi))
        
        #m
        mkm = value * 0.001
        mhm = value * 0.01
        mdam = value * 0.1
        mdm = value * 10
        mcm = value * 100
        mmm = value * 1000
        min = value * 39.370079
        mft = value * 3.28084
        myd = value * 1.093613
        mmi = value * 0.000621371      
        mkm1 = QMessageBox()
        mkm1.setText(str(mkm))
        mhm1 = QMessageBox()
        mhm1.setText(str(mhm))
        mdam1 = QMessageBox()
        mdam1.setText(str(mdam))
        mdm1 = QMessageBox()
        mdm1.setText(str(mdm))
        mcm1 = QMessageBox()
        mcm1.setText(str(mcm))
        mmm1 = QMessageBox()
        mmm1.setText(str(mmm))
        min1 = QMessageBox()
        min1.setText(str(min))
        mft1 = QMessageBox()
        mft1.setText(str(mft))
        myd1 = QMessageBox()
        myd1.setText(str(myd))
        mmi1 = QMessageBox()
        mmi1.setText(str(mmi))
        
        #dm
        dmkm = value * 0.0001
        dmhm = value * 0.001
        dmdam = value * 0.01
        dmm = value * 0.1
        dmcm = value * 10
        dmmm = value * 100
        dmin = value * 3.9370079
        dmft = value * 0.328084
        dmyd = value * 0.1093613
        dmmi = value * 0.0000621371       
        dmkm1 = QMessageBox()
        dmkm1.setText(str(dmkm))
        dmhm1 = QMessageBox()
        dmhm1.setText(str(dmhm))
        dmdam1 = QMessageBox()
        dmdam1.setText(str(dmdam))
        dmm1 = QMessageBox()
        dmm1.setText(str(dmm))
        dmcm1 = QMessageBox()
        dmcm1.setText(str(dmcm))
        dmmm1 = QMessageBox()
        dmmm1.setText(str(dmmm))
        dmin1 = QMessageBox()
        dmin1.setText(str(dmin))
        dmft1 = QMessageBox()
        dmft1.setText(str(dmft))
        dmyd1 = QMessageBox()
        dmyd1.setText(str(dmyd))
        dmmi1 = QMessageBox()
        dmmi1.setText(str(dmmi))
        
        #cm
        cmkm = value * 0.00001
        cmhm = value * 0.0001
        cmdam = value * 0.001
        cmm = value * 0.01
        cmdm = value * 0.1
        cmmm = value * 10
        cmin = value * 0.39370079
        cmft = value * 0.0328084
        cmyd = value * 0.01093613
        cmmi = value * 0.0000062137
        
        cmkm1 = QMessageBox()
        cmkm1.setText(str(cmkm))
        cmhm1 = QMessageBox()
        cmhm1.setText(str(cmhm))
        cmdam1 = QMessageBox()
        cmdam1.setText(str(cmdam))
        cmm1 = QMessageBox()
        cmm1.setText(str(cmm))
        cmdm1 = QMessageBox()
        cmdm1.setText(str(cmdm))
        cmmm1 = QMessageBox()
        cmmm1.setText(str(cmmm))
        cmin1 = QMessageBox()
        cmin1.setText(str(cmin))
        cmft1 = QMessageBox()
        cmft1.setText(str(cmft))
        cmyd1 = QMessageBox()
        cmyd1.setText(str(cmyd))
        cmmi1 = QMessageBox()
        cmmi1.setText(str(cmmi))
        
        #mm
        mmkm = value * 0.000001
        mmhm = value * 0.00001
        mmdam = value * 0.0001
        mmm = value * 0.001
        mmdm = value * 0.01
        mmcm = value * 0.1
        mmin = value * 0.039370079
        mmft = value * 0.00328084
        mmyd = value * 0.001093613
        mmmi = value * 0.00000062137     
        
        mmkm1 = QMessageBox()
        mmkm1.setText(str(mmkm))
        mmhm1 = QMessageBox()
        mmhm1.setText(str(mmhm))
        mmdam1 = QMessageBox()
        mmdam1.setText(str(mmdam))
        mmm1 = QMessageBox()
        mmm1.setText(str(mmm))
        mmdm1 = QMessageBox()
        mmdm1.setText(str(mmdm))
        mmcm1 = QMessageBox()
        mmcm1.setText(str(mmcm))
        mmin1 = QMessageBox()
        mmin1.setText(str(mmin))
        mmft1 = QMessageBox()
        mmft1.setText(str(mmft))
        mmyd1 = QMessageBox()
        mmyd1.setText(str(mmyd))
        mmmi1 = QMessageBox()
        mmmi1.setText(str(mmmi))
        
        #in
        inkm = value * 0.0000254
        inhm = value * 0.000254
        indam = value * 0.00254
        inm = value * 0.0254
        indm = value * 0.254
        incm = value * 2.54
        inmm = value * 25.4
        inft = value / 12
        inyd = value / 36
        inmi = value / 63360
        
        inkm1 = QMessageBox()
        inkm1.setText(str(inkm))
        inhm1 = QMessageBox()
        inhm1.setText(str(inhm))
        indam1 = QMessageBox()
        indam1.setText(str(indam))
        inm1 = QMessageBox()
        inm1.setText(str(inm))
        indm1 = QMessageBox()
        indm1.setText(str(indm))
        incm1 = QMessageBox()
        incm1.setText(str(incm))
        inmm1 = QMessageBox()
        inmm1.setText(str(inmm))
        inft1 = QMessageBox()
        inft1.setText(str(inft))
        inyd1 = QMessageBox()
        inyd1.setText(str(inyd))
        inmi1 = QMessageBox()
        inmi1.setText(str(inmi))
              
        #ft
        ftkm = value * 0.0003048
        fthm = value * 0.003048
        ftdam = value * 0.03048
        ftm = value * 0.3048
        ftdm = value * 3.048
        ftcm = value * 30.48
        ftmm = value * 304.8
        ftin = value * 12
        ftyd = value / 3
        ftmi = value / 5280
        
        ftkm1 = QMessageBox()
        ftkm1.setText(str(ftkm))
        fthm1 = QMessageBox()
        fthm1.setText(str(fthm))
        ftdam1 = QMessageBox()
        ftdam1.setText(str(ftdam))
        ftm1 = QMessageBox()
        ftm1.setText(str(ftm))
        ftdm1 = QMessageBox()
        ftdm1.setText(str(ftdm))
        ftcm1 = QMessageBox()
        ftcm1.setText(str(ftcm))
        ftmm1 = QMessageBox()
        ftmm1.setText(str(ftmm))
        ftin1 = QMessageBox()
        ftin1.setText(str(ftin))
        ftyd1 = QMessageBox()
        ftyd1.setText(str(ftyd))
        ftmi1 = QMessageBox()
        ftmi1.setText(str(ftmi))
        
        #yd
        ydkm = value * 0.0009144
        ydhm = value * 0.009144
        yddam = value * 0.09144
        ydm = value * 0.9144
        yddm = value * 9.144
        ydcm = value * 91.44
        ydmm = value * 914.4
        ydin = value * 36
        ydft = value * 3
        ydmi = value / 1760
        
        ydkm1 = QMessageBox()
        ydkm1.setText(str(ydkm))
        ydhm1 = QMessageBox()
        ydhm1.setText(str(ydhm))
        yddam1 = QMessageBox()
        yddam1.setText(str(yddam))
        ydm1 = QMessageBox()
        ydm1.setText(str(ydm))
        yddm1 = QMessageBox()
        yddm1.setText(str(yddm))
        ydcm1 = QMessageBox()
        ydcm1.setText(str(ydcm))
        ydmm1 = QMessageBox()
        ydmm1.setText(str(ydmm))
        ydin1 = QMessageBox()
        ydin1.setText(str(ydin))
        ydft1 = QMessageBox()
        ydft1.setText(str(ydft))
        ydmi1 = QMessageBox()
        ydmi1.setText(str(ydmi))
        
        #mi
        mikm = value * 1.609344
        mihm = value * 16.09344
        midam = value * 160.9344
        mim = value * 1609.344
        midm = value * 16093.44
        micm = value * 160934.4
        mimm = value * 1609344
        miin = value * 63360
        mift = value * 5280
        miyd = value * 1760
        
        mikm1 = QMessageBox()
        mikm1.setText(str(mikm))
        mihm1 = QMessageBox()
        mihm1.setText(str(mihm))
        midam1 = QMessageBox()
        midam1.setText(str(midam))
        mim1 = QMessageBox()
        mim1.setText(str(mim))
        midm1 = QMessageBox()
        midm1.setText(str(midm))
        micm1 = QMessageBox()
        micm1.setText(str(micm))
        mimm1 = QMessageBox()
        mimm1.setText(str(mimm))
        miin1 = QMessageBox()
        miin1.setText(str(miin))
        mift1 = QMessageBox()
        mift1.setText(str(mift))
        miyd1 = QMessageBox()
        miyd1.setText(str(miyd))
        
        
        if self.chose.currentText() == "Kilometer" and self.end.currentText() == "Hectometer":
            kmhm1.setWindowTitle("km to hm")
            kmhm1.exec()
            
        elif self.chose.currentText() == "Kilometer" and self.end.currentText() == "Decameter":
            kmdam1.setWindowTitle("km to dam")
            kmdam1.exec()
            
        elif self.chose.currentText() == "Kilometer" and self.end.currentText() == "Meter":
            kmm1.setWindowTitle("km to m")
            kmm1.exec()
        elif self.chose.currentText() == "Kilometer" and self.end.currentText() == "Decimeter":
            kmdm1.setWindowTitle("km to dam")
            kmdm1.exec()
            
        elif self.chose.currentText() == "Kilometer" and self.end.currentText() == "Centimeter":
            kmcm1.setWindowTitle("km to cm")
            kmcm1.exec()
            
        elif self.chose.currentText() == "Kilometer" and self.end.currentText() == "Milimeter":
            kmmm1.setWindowTitle("km to mm")
            kmmm1.exec() 
                        
        elif self.chose.currentText() == "Kilometer" and self.end.currentText() == "Inch":
            kmin1.setWindowTitle("km to in")
            kmin1.exec()  
                      
        elif self.chose.currentText() == "Kilometer" and self.end.currentText() == "Feet":
            kmft1.setWindowTitle("km to ft")
            kmft1.exec() 
                      
        elif self.chose.currentText() == "Kilometer" and self.end.currentText() == "Yard":
            kmyd1.setWindowTitle("km to yd")
            kmyd1.exec()  
                     
        elif self.chose.currentText() == "Kilometer" and self.end.currentText() == "Mile":
            kmmi1.setWindowTitle("km to mi")
            kmmi1.exec()
            
            
            
            
        elif self.chose.currentText() == "Hectometer" and self.end.currentText() == "Kilometer":
            hmkm1.setWindowTitle("hm to km")
            hmkm1.exec()

        elif self.chose.currentText() == "Hectometer" and self.end.currentText() == "Decameter":
            hmdam1.setWindowTitle("hm to dam")
            hmdam1.exec()

        elif self.chose.currentText() == "Hectometer" and self.end.currentText() == "Meter":
            hmm1.setWindowTitle("hm to m")
            hmm1.exec()

        elif self.chose.currentText() == "Hectometer" and self.end.currentText() == "Decimeter":
            hmdm1.setWindowTitle("hm to dm")
            hmdm1.exec()

        elif self.chose.currentText() == "Hectometer" and self.end.currentText() == "Centimeter":
            hmcm1.setWindowTitle("hm to cm")
            hmcm1.exec()

        elif self.chose.currentText() == "Hectometer" and self.end.currentText() == "Milimeter":
            hmmm1.setWindowTitle("hm to mm")
            hmmm1.exec()

        elif self.chose.currentText() == "Hectometer" and self.end.currentText() == "Inch":
            hmin1.setWindowTitle("hm to in")
            hmin1.exec()

        elif self.chose.currentText() == "Hectometer" and self.end.currentText() == "Feet":
            hmft1.setWindowTitle("hm to ft")
            hmft1.exec()

        elif self.chose.currentText() == "Hectometer" and self.end.currentText() == "Yard":
            hmyd1.setWindowTitle("hm to yd")
            hmyd1.exec()

        elif self.chose.currentText() == "Hectometer" and self.end.currentText() == "Mile":
            hmmi1.setWindowTitle("hm to mi")
            hmmi1.exec()




        elif self.chose.currentText() == "Decameter" and self.end.currentText() == "Kilometer":
            damkm1.setWindowTitle("dam to km")
            damkm1.exec()

        elif self.chose.currentText() == "Decameter" and self.end.currentText() == "Hectometer":
            damhm1.setWindowTitle("dam to hm")
            damhm1.exec()

        elif self.chose.currentText() == "Decameter" and self.end.currentText() == "Meter":
            damm1.setWindowTitle("dam to m")
            damm1.exec()

        elif self.chose.currentText() == "Decameter" and self.end.currentText() == "Decimeter":
            damdm1.setWindowTitle("dam to dm")
            damdm1.exec()

        elif self.chose.currentText() == "Decameter" and self.end.currentText() == "Centimeter":
            damcm1.setWindowTitle("dam to cm")
            damcm1.exec()

        elif self.chose.currentText() == "Decameter" and self.end.currentText() == "Milimeter":
            damml1.setWindowTitle("dam to mm")
            damml1.exec()

        elif self.chose.currentText() == "Decameter" and self.end.currentText() == "Inch":
            damin1.setWindowTitle("dam to in")
            damin1.exec()

        elif self.chose.currentText() == "Decameter" and self.end.currentText() == "Feet":
            damft1.setWindowTitle("dam to ft")
            damft1.exec()

        elif self.chose.currentText() == "Decameter" and self.end.currentText() == "Yard":
            damyd1.setWindowTitle("dam to yd")
            damyd1.exec()

        elif self.chose.currentText() == "Decameter" and self.end.currentText() == "Mile":
            dammi1.setWindowTitle("dam to mi")
            dammi1.exec()




        elif self.chose.currentText() == "Meter" and self.end.currentText() == "Kilometer":
            mkm1.setWindowTitle("m to km")
            mkm1.exec()

        elif self.chose.currentText() == "Meter" and self.end.currentText() == "Hectometer":
            mhm1.setWindowTitle("m to hm")
            mhm1.exec()

        elif self.chose.currentText() == "Meter" and self.end.currentText() == "Decameter":
            mdam1.setWindowTitle("m to dam")
            mdam1.exec()

        elif self.chose.currentText() == "Meter" and self.end.currentText() == "Decimeter":
            mdm1.setWindowTitle("m to dm")
            mdm1.exec()

        elif self.chose.currentText() == "Meter" and self.end.currentText() == "Centimeter":
            mcm1.setWindowTitle("m to cm")
            mcm1.exec()

        elif self.chose.currentText() == "Meter" and self.end.currentText() == "Milimeter":
            mmm1.setWindowTitle("m to mm")
            mmm1.exec()

        elif self.chose.currentText() == "Meter" and self.end.currentText() == "Inch":
            min1.setWindowTitle("m to in")
            min1.exec()

        elif self.chose.currentText() == "Meter" and self.end.currentText() == "Feet":
            mft1.setWindowTitle("m to ft")
            mft1.exec()

        elif self.chose.currentText() == "Meter" and self.end.currentText() == "Yard":
            myd1.setWindowTitle("m to yd")
            myd1.exec()

        elif self.chose.currentText() == "Meter" and self.end.currentText() == "Mile":
            mmi1.setWindowTitle("m to mi")
            mmi1.exec()




        elif self.chose.currentText() == "Decimeter" and self.end.currentText() == "Kilometer":
            dmkm1.setWindowTitle("dm to km")
            dmkm1.exec()

        elif self.chose.currentText() == "Decimeter" and self.end.currentText() == "Hectometer":
            dmhm1.setWindowTitle("dm to hm")
            dmhm1.exec()

        elif self.chose.currentText() == "Decimeter" and self.end.currentText() == "Decameter":
            dmdam1.setWindowTitle("dm to dam")
            dmdam1.exec()

        elif self.chose.currentText() == "Decimeter" and self.end.currentText() == "Meter":
            dmm1.setWindowTitle("dm to m")
            dmm1.exec()

        elif self.chose.currentText() == "Decimeter" and self.end.currentText() == "Centimeter":
            dmcm1.setWindowTitle("dm to cm")
            dmcm1.exec()

        elif self.chose.currentText() == "Decimeter" and self.end.currentText() == "Milimeter":
            dmmm1.setWindowTitle("dm to mm")
            dmmm1.exec()

        elif self.chose.currentText() == "Decimeter" and self.end.currentText() == "Inch":
            dmin1.setWindowTitle("dm to in")
            dmin1.exec()

        elif self.chose.currentText() == "Decimeter" and self.end.currentText() == "Feet":
            dmft1.setWindowTitle("dm to ft")
            dmft1.exec()

        elif self.chose.currentText() == "Decimeter" and self.end.currentText() == "Yard":
            dmyd1.setWindowTitle("dm to yd")
            dmyd1.exec()

        elif self.chose.currentText() == "Decimeter" and self.end.currentText() == "Mile":
            dmmi1.setWindowTitle("dm to mi")
            dmmi1.exec()




        elif self.chose.currentText() == "Centimeter" and self.end.currentText() == "Kilometer":
            cmkm1.setWindowTitle("cm to km")
            cmkm1.exec()

        elif self.chose.currentText() == "Centimeter" and self.end.currentText() == "Hectometer":
            cmhm1.setWindowTitle("cm to hm")
            cmhm1.exec()

        elif self.chose.currentText() == "Centimeter" and self.end.currentText() == "Decameter":
            cmdam1.setWindowTitle("cm to dam")
            cmdam1.exec()

        elif self.chose.currentText() == "Centimeter" and self.end.currentText() == "Meter":
            cmm1.setWindowTitle("cm to m")
            cmm1.exec()

        elif self.chose.currentText() == "Centimeter" and self.end.currentText() == "Decimeter":
            cmdm1.setWindowTitle("cm to dm")
            cmdm1.exec()

        elif self.chose.currentText() == "Centimeter" and self.end.currentText() == "Milimeter":
            cmmm1.setWindowTitle("cm to mm")
            cmmm1.exec()

        elif self.chose.currentText() == "Centimeter" and self.end.currentText() == "Inch":
            cmin1.setWindowTitle("cm to in")
            cmin1.exec()

        elif self.chose.currentText() == "Centimeter" and self.end.currentText() == "Feet":
            cmft1.setWindowTitle("cm to ft")
            cmft1.exec()

        elif self.chose.currentText() == "Centimeter" and self.end.currentText() == "Yard":
            cmyd1.setWindowTitle("cm to yd")
            cmyd1.exec()

        elif self.chose.currentText() == "Centimeter" and self.end.currentText() == "Mile":
            cmmi1.setWindowTitle("cm to mi")
            cmmi1.exec()




        elif self.chose.currentText() == "Milimeter" and self.end.currentText() == "Kilometer":
            mmkm1.setWindowTitle("mm to km")
            mmkm1.exec()

        elif self.chose.currentText() == "Milimeter" and self.end.currentText() == "Hectometer":
            mmhm1.setWindowTitle("mm to hm")
            mmhm1.exec()

        elif self.chose.currentText() == "Milimeter" and self.end.currentText() == "Decameter":
            mmdam1.setWindowTitle("mm to dam")
            mmdam1.exec()

        elif self.chose.currentText() == "Milimeter" and self.end.currentText() == "Meter":
            mmm1.setWindowTitle("mm to m")
            mmm1.exec()

        elif self.chose.currentText() == "Milimeter" and self.end.currentText() == "Decimeter":
            mmdm1.setWindowTitle("mm to dm")
            mmdm1.exec()

        elif self.chose.currentText() == "Milimeter" and self.end.currentText() == "Centimeter":
            mmcm1.setWindowTitle("mm to cm")
            mmcm1.exec()

        elif self.chose.currentText() == "Milimeter" and self.end.currentText() == "Inch":
            mmin1.setWindowTitle("mm to in")
            mmin1.exec()

        elif self.chose.currentText() == "Milimeter" and self.end.currentText() == "Feet":
            mmft1.setWindowTitle("mm to ft")
            mmft1.exec()

        elif self.chose.currentText() == "Milimeter" and self.end.currentText() == "Yard":
            mmyd1.setWindowTitle("mm to yd")
            mmyd1.exec()

        elif self.chose.currentText() == "Milimeter" and self.end.currentText() == "Mile":
            mmmi1.setWindowTitle("mm to mi")
            mmmi1.exec()




        elif self.chose.currentText() == "Inch" and self.end.currentText() == "Kilometer":
            inkm1.setWindowTitle("in to km")
            inkm1.exec()

        elif self.chose.currentText() == "Inch" and self.end.currentText() == "Hectometer":
            inhm1.setWindowTitle("in to hm")
            inhm1.exec()

        elif self.chose.currentText() == "Inch" and self.end.currentText() == "Decameter":
            indam1.setWindowTitle("in to dam")
            indam1.exec()

        elif self.chose.currentText() == "Inch" and self.end.currentText() == "Meter":
            inm1.setWindowTitle("in to m")
            inm1.exec()

        elif self.chose.currentText() == "Inch" and self.end.currentText() == "Decimeter":
            indm1.setWindowTitle("in to dm")
            indm1.exec()

        elif self.chose.currentText() == "Inch" and self.end.currentText() == "Centimeter":
            incm1.setWindowTitle("in to cm")
            incm1.exec()

        elif self.chose.currentText() == "Inch" and self.end.currentText() == "Milimeter":
            inmm1.setWindowTitle("in to mm")
            inmm1.exec()

        elif self.chose.currentText() == "Inch" and self.end.currentText() == "Feet":
            inft1.setWindowTitle("in to ft")
            inft1.exec()

        elif self.chose.currentText() == "Inch" and self.end.currentText() == "Yard":
            inyd1.setWindowTitle("in to yd")
            inyd1.exec()

        elif self.chose.currentText() == "Inch" and self.end.currentText() == "Mile":
            inmi1.setWindowTitle("in to mi")
            inmi1.exec()




        elif self.chose.currentText() == "Feet" and self.end.currentText() == "Kilometer":
            ftkm1.setWindowTitle("ft to km")
            ftkm1.exec()

        elif self.chose.currentText() == "Feet" and self.end.currentText() == "Hectometer":
            fthm1.setWindowTitle("ft to hm")
            fthm1.exec()

        elif self.chose.currentText() == "Feet" and self.end.currentText() == "Decameter":
            ftdam1.setWindowTitle("ft to dam")
            ftdam1.exec()

        elif self.chose.currentText() == "Feet" and self.end.currentText() == "Meter":
            ftm1.setWindowTitle("ft to m")
            ftm1.exec()

        elif self.chose.currentText() == "Feet" and self.end.currentText() == "Decimeter":
            ftdm1.setWindowTitle("ft to dm")
            ftdm1.exec()

        elif self.chose.currentText() == "Feet" and self.end.currentText() == "Centimeter":
            ftcm1.setWindowTitle("ft to cm")
            ftcm1.exec()

        elif self.chose.currentText() == "Feet" and self.end.currentText() == "Milimeter":
            ftmm1.setWindowTitle("ft to mm")
            ftmm1.exec()

        elif self.chose.currentText() == "Feet" and self.end.currentText() == "Inch":
            ftin1.setWindowTitle("ft to in")
            ftin1.exec()

        elif self.chose.currentText() == "Feet" and self.end.currentText() == "Yard":
            ftyd1.setWindowTitle("ft to yd")
            ftyd1.exec()

        elif self.chose.currentText() == "Feet" and self.end.currentText() == "Mile":
            ftmi1.setWindowTitle("ft to mi")
            ftmi1.exec()




        elif self.chose.currentText() == "Yard" and self.end.currentText() == "Kilometer":
            ydkm1.setWindowTitle("yd to km")
            ydkm1.exec()

        elif self.chose.currentText() == "Yard" and self.end.currentText() == "Hectometer":
            ydhm1.setWindowTitle("yd to hm")
            ydhm1.exec()

        elif self.chose.currentText() == "Yard" and self.end.currentText() == "Decameter":
            yddam1.setWindowTitle("yd to dam")
            yddam1.exec()

        elif self.chose.currentText() == "Yard" and self.end.currentText() == "Meter":
            ydm1.setWindowTitle("yd to m")
            ydm1.exec()

        elif self.chose.currentText() == "Yard" and self.end.currentText() == "Decimeter":
            yddm1.setWindowTitle("yd to dm")
            yddm1.exec()

        elif self.chose.currentText() == "Yard" and self.end.currentText() == "Centimeter":
            ydcm1.setWindowTitle("yd to cm")
            ydcm1.exec()

        elif self.chose.currentText() == "Yard" and self.end.currentText() == "Milimeter":
            ydmm1.setWindowTitle("yd to mm")
            ydmm1.exec()

        elif self.chose.currentText() == "Yard" and self.end.currentText() == "Inch":
            ydin1.setWindowTitle("yd to in")
            ydin1.exec()

        elif self.chose.currentText() == "Yard" and self.end.currentText() == "Feet":
            ydft1.setWindowTitle("yd to ft")
            ydft1.exec()

        elif self.chose.currentText() == "Yard" and self.end.currentText() == "Mile":
            ydmi1.setWindowTitle("yd to mi")
            ydmi1.exec()
            
            
            

        elif self.chose.currentText() == "Mile" and self.end.currentText() == "Kilometer":
            mikm1.setWindowTitle("mi to km")
            mikm1.exec()

        elif self.chose.currentText() == "Mile" and self.end.currentText() == "Hectometer":
            mihm1.setWindowTitle("mi to hm")
            mihm1.exec()

        elif self.chose.currentText() == "Mile" and self.end.currentText() == "Decameter":
            midam1.setWindowTitle("mi to dam")
            midam1.exec()

        elif self.chose.currentText() == "Mile" and self.end.currentText() == "Meter":
            mim1.setWindowTitle("mi to m")
            mim1.exec()

        elif self.chose.currentText() == "Mile" and self.end.currentText() == "Decimeter":
            midm1.setWindowTitle("mi to dm")
            midm1.exec()

        elif self.chose.currentText() == "Mile" and self.end.currentText() == "Centimeter":
            micm1.setWindowTitle("mi to cm")
            micm1.exec()

        elif self.chose.currentText() == "Mile" and self.end.currentText() == "Milimeter":
            mimm1.setWindowTitle("mi to mm")
            mimm1.exec()

        elif self.chose.currentText() == "Mile" and self.end.currentText() == "Inch":
            miin1.setWindowTitle("mi to in")
            miin1.exec()

        elif self.chose.currentText() == "Mile" and self.end.currentText() == "Feet":
            mift1.setWindowTitle("mi to ft")
            mift1.exec()

        elif self.chose.currentText() == "Mile" and self.end.currentText() == "Yard":
            miyd1.setWindowTitle("mi to yd")
            miyd1.exec()
            
            

        #if combobox teks same 
        else :
            lert = QMessageBox()
            lert.setText("Choose a Valid Option")
            lert.setWindowTitle("Error")
            lert.exec()      

        



