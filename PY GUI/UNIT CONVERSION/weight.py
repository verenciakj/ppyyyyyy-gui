from PyQt6.QtWidgets import QMessageBox,QWidget,QLineEdit,QLabel,QPushButton,QComboBox,QListWidget,QVBoxLayout,QHBoxLayout

class conversion2(QWidget):
    def __init__(self):
        super().__init__()
        self.test()

    def test(self):
        self.setWindowTitle("Weight Unit Conversion")
        self.setFixedSize(400,150)
        #main layout
        layout = QVBoxLayout()

        #base layout
        fromlayout = QHBoxLayout()

        #text and first combobox
        self.input = QLineEdit()
        self.input.setPlaceholderText("Insert number . . .")
        self.chose = QComboBox()
        self.chose.addItems(["Ton","Kilogram","Hectogram","Dekagram","Gram","Decigram","Centigram","Milligram","Ounce","Pound"])
        fromlayout.addWidget(self.input)
        fromlayout.addWidget(self.chose)

        #top title
        self.label = QLabel("Base Weight")

        #layouting pt1
        layout.addWidget(self.label)
        layout.addLayout(fromlayout)

        #setting the layout
        self.setLayout(layout)

        #second title
        self.write = QLabel("Convert to:")
        layout.addWidget(self.write)

        #second combobox
        self.end = QComboBox()
        self.end.addItems(["Ton","Kilogram","Hectogram","Dekagram","Gram","Decigram","Centigram","Milligram","Ounce","Pound"])
        layout.addWidget(self.end)

        #the button
        self.buttons = QPushButton("Convert")
        self.buttons.clicked.connect(self.buttonss)
        layout.addWidget(self.buttons)
        
     #working the l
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
          
        #kg
        kghg = value*10         
        kgdag = value*100      
        kgg = value*1000       
        kgdg = value*10000      
        kgcg = value*100000     
        kgmg = value*1000000
        kglb = value*2.20462    
        kgoz = value*35.274     
        kgt = value/1000 
        
        kghg1 = QMessageBox()
        kghg1.setText(str(kghg))
        kgdag1 = QMessageBox()
        kgdag1.setText(str(kgdag))
        kgg1 = QMessageBox()
        kgg1.setText(str(kgg))
        kgdg1 = QMessageBox()
        kgdg1.setText(str(kgdg))
        kgcg1 = QMessageBox()
        kgcg1.setText(str(kgcg))
        kgmg1 = QMessageBox()
        kgmg1.setText(str(kgmg))
        kglb1 = QMessageBox()
        kglb1.setText(str(kglb))
        kgoz1 = QMessageBox()
        kgoz1.setText(str(kgoz))
        kgt1 = QMessageBox()
        kgt1.setText(str(kgt))
        
        #hg
        hgkg = value / 10
        hgdag = value * 10
        hgg = value * 100
        hgdg = value * 1000
        hgcg = value * 10000
        hgmg = value * 100000
        hglb = value * 0.220462
        hgoz = value * 3.5274
        hgt = value / 10000
        
        hgkg1 = QMessageBox()
        hgkg1.setText(str(hgkg))
        hgdag1 = QMessageBox()
        hgdag1.setText(str(hgdag))
        hgg1 = QMessageBox()
        hgg1.setText(str(hgg))
        hgdg1 = QMessageBox()
        hgdg1.setText(str(hgdg))
        hgcg1 = QMessageBox()
        hgcg1.setText(str(hgcg))
        hgmg1 = QMessageBox()
        hgmg1.setText(str(hgmg))
        hglb1 = QMessageBox()
        hglb1.setText(str(hglb))
        hgoz1 = QMessageBox()
        hgoz1.setText(str(hgoz))
        hgt1 = QMessageBox()
        hgt1.setText(str(hgt))

        #dag
        dagkg = value / 100
        daghg = value / 10
        dagg = value * 10
        dagdg = value * 100
        dagcg = value * 1000
        dagmg = value * 10000
        daglb = value * 0.0220462
        dagoz = value * 0.35274
        dagt = value / 100000
        
        dagkg1 = QMessageBox()
        dagkg1.setText(str(dagkg))
        daghg1 = QMessageBox()
        daghg1.setText(str(daghg))
        dagg1 = QMessageBox()
        dagg1.setText(str(dagg))
        dagdg1 = QMessageBox()
        dagdg1.setText(str(dagdg))
        dagcg1 = QMessageBox()
        dagcg1.setText(str(dagcg))
        dagmg1 = QMessageBox()
        dagmg1.setText(str(dagmg))
        daglb1 = QMessageBox()
        daglb1.setText(str(daglb))
        dagoz1 = QMessageBox()
        dagoz1.setText(str(dagoz))
        dagt1 = QMessageBox()
        dagt1.setText(str(dagt))
                
        #g
        gkg = value / 1000
        ghg = value / 100
        gdag = value / 10
        gdg = value * 10
        gcg = value * 100
        gmg = value * 1000
        glb = value * 0.00220462
        goz = value * 0.035274
        gt = value / 1000000
        
        gkg1 = QMessageBox()
        gkg1.setText(str(gkg))
        ghg1 = QMessageBox()
        ghg1.setText(str(ghg))
        gdag1 = QMessageBox()
        gdag1.setText(str(gdag))
        gdg1 = QMessageBox()
        gdg1.setText(str(gdg))
        gcg1 = QMessageBox()
        gcg1.setText(str(gcg))
        gmg1 = QMessageBox()
        gmg1.setText(str(gmg))
        glb1 = QMessageBox()
        glb1.setText(str(glb))
        goz1 = QMessageBox()
        goz1.setText(str(goz))
        gt1 = QMessageBox()
        gt1.setText(str(gt))

        #dg
        dgkg = value / 10000
        dghg = value / 1000
        dgdag = value / 100
        dgg = value / 10
        dgcg = value * 10
        dgmg = value * 100
        dglb = value * 0.000220462
        dgoz = value * 0.0035274
        dgt = value / 10000000
        
        dgkg1 = QMessageBox()
        dgkg1.setText(str(dgkg))
        dghg1 = QMessageBox()
        dghg1.setText(str(dghg))
        dgdag1 = QMessageBox()
        dgdag1.setText(str(dgdag))
        dgg1 = QMessageBox()
        dgg1.setText(str(dgg))
        dgcg1 = QMessageBox()
        dgcg1.setText(str(dgcg))
        dgmg1 = QMessageBox()
        dgmg1.setText(str(dgmg))
        dglb1 = QMessageBox()
        dglb1.setText(str(dglb))
        dgoz1 = QMessageBox()
        dgoz1.setText(str(dgoz))
        dgt1 = QMessageBox()
        dgt1.setText(str(dgt))

        #cg
        cgkg = value / 100000
        cghg = value / 10000
        cgdag = value / 1000
        cgg = value / 100
        cgdg = value / 10
        cgmg = value * 10
        cglb = value * 0.0000220462
        cgoz = value * 0.00035274
        cgt = value / 100000000
        
        cgkg1 = QMessageBox()
        cgkg1.setText(str(cgkg))
        cghg1 = QMessageBox()
        cghg1.setText(str(cghg))
        cgdag1 = QMessageBox()
        cgdag1.setText(str(cgdag))
        cgg1 = QMessageBox()
        cgg1.setText(str(cgg))
        cgdg1 = QMessageBox()
        cgdg1.setText(str(cgdg))
        cgmg1 = QMessageBox()
        cgmg1.setText(str(cgmg))
        cglb1 = QMessageBox()
        cglb1.setText(str(cglb))
        cgoz1 = QMessageBox()
        cgoz1.setText(str(cgoz))
        cgt1 = QMessageBox()
        cgt1.setText(str(cgt))

        #mg
        mgkg = value / 1000000
        mghg = value / 100000
        mgdag = value / 10000
        mgg = value / 1000
        mgdg = value / 100
        mgcg = value / 10
        mglb = value * 0.00000220462
        mgoz = value * 0.000035274
        mgt = value / 1000000000
        
        mgkg1 = QMessageBox()
        mgkg1.setText(str(mgkg))
        mghg1 = QMessageBox()
        mghg1.setText(str(mghg))
        mgdag1 = QMessageBox()
        mgdag1.setText(str(mgdag))
        mgg1 = QMessageBox()
        mgg1.setText(str(mgg))
        mgdg1 = QMessageBox()
        mgdg1.setText(str(mgdg))
        mgcg1 = QMessageBox()
        mgcg1.setText(str(mgcg))
        mglb1 = QMessageBox()
        mglb1.setText(str(mglb))
        mgoz1 = QMessageBox()
        mgoz1.setText(str(mgoz))
        mgt1 = QMessageBox()
        mgt1.setText(str(mgt))

        #lb
        lbkg = value / 2.20462
        lbhg = value * 4.53592
        lbdag = value * 45.3592
        lbg = value * 453.592
        lbdg = value * 4535.92
        lbcg = value * 45359.2
        lbmg = value * 453592
        lboz = value * 16
        lbt = value / 2204.62
        
        lbkg1 = QMessageBox()
        lbkg1.setText(str(lbkg))
        lbhg1 = QMessageBox()
        lbhg1.setText(str(lbhg))
        lbdag1 = QMessageBox()
        lbdag1.setText(str(lbdag))
        lbg1 = QMessageBox()
        lbg1.setText(str(lbg))
        lbdg1 = QMessageBox()
        lbdg1.setText(str(lbdg))
        lbcg1 = QMessageBox()
        lbcg1.setText(str(lbcg))
        lbmg1 = QMessageBox()
        lbmg1.setText(str(lbmg))
        lboz1 = QMessageBox()
        lboz1.setText(str(lboz))
        lbt1 = QMessageBox()
        lbt1.setText(str(lbt))

        #oz
        ozkg = value / 35.274
        ozhg = value * 2.83495
        ozdag = value * 28.3495
        ozg = value * 28.3495
        ozdg = value * 283.495
        ozcg = value * 2834.95
        ozmg = value * 28349.5
        ozlb = value / 16
        ozt = value / 35274
        
        ozkg1 = QMessageBox()
        ozkg1.setText(str(ozkg))
        ozhg1 = QMessageBox()
        ozhg1.setText(str(ozhg))
        ozdag1 = QMessageBox()
        ozdag1.setText(str(ozdag))
        ozg1 = QMessageBox()
        ozg1.setText(str(ozg))
        ozdg1 = QMessageBox()
        ozdg1.setText(str(ozdg))
        ozcg1 = QMessageBox()
        ozcg1.setText(str(ozcg))
        ozmg1 = QMessageBox()
        ozmg1.setText(str(ozmg))
        ozlb1 = QMessageBox()
        ozlb1.setText(str(ozlb))
        ozt1 = QMessageBox()
        ozt1.setText(str(ozt))

        #t
        tkg = value * 1000
        thg = value * 10000
        tdag = value * 100000
        tg = value * 1000000
        tdg = value * 10000000
        tcg = value * 100000000
        tmg = value * 1000000000
        tlb = value * 2204.62
        toz = value * 35274
        
        tkg1 = QMessageBox()
        tkg1.setText(str(tkg))
        thg1 = QMessageBox()
        thg1.setText(str(thg))
        tdag1 = QMessageBox()
        tdag1.setText(str(tdag))
        tg1 = QMessageBox()
        tg1.setText(str(tg))
        tdg1 = QMessageBox()
        tdg1.setText(str(tdg))
        tcg1 = QMessageBox()
        tcg1.setText(str(tcg))
        tmg1 = QMessageBox()
        tmg1.setText(str(tmg))
        tlb1 = QMessageBox()
        tlb1.setText(str(tlb))
        toz1 = QMessageBox()
        toz1.setText(str(toz))
        
        
        
        if self.chose.currentText() == "Kilogram" and self.end.currentText() == "Hectogram":
            kghg1.setWindowTitle("kg to hg")
            kghg1.exec()
        elif self.chose.currentText() == "Kilogram" and self.end.currentText() == "Dekagram":
            kgdag1.setWindowTitle("kg to dag")
            kgdag1.exec()
        elif self.chose.currentText() == "Kilogram" and self.end.currentText() == "Gram":
            kgg1.setWindowTitle("kg to g")
            kgg1.exec()
        elif self.chose.currentText() == "Kilogram" and self.end.currentText() == "Decigram":
            kgdg1.setWindowTitle("kg to dg")
            kgdg1.exec()
        elif self.chose.currentText() == "Kilogram" and self.end.currentText() == "Centigram":
            kgcg1.setWindowTitle("kg to cg")
            kgcg1.exec()
        elif self.chose.currentText() == "Kilogram" and self.end.currentText() == "Milligram":
            kgmg1.setWindowTitle("kg to mg")
            kgmg1.exec()
        elif self.chose.currentText() == "Kilogram" and self.end.currentText() == "Pound":
            kglb1.setWindowTitle("kg to lb")
            kglb1.exec()
        elif self.chose.currentText() == "Kilogram" and self.end.currentText() == "Ounce":
            kgoz1.setWindowTitle("kg to oz")
            kgoz1.exec()
        elif self.chose.currentText() == "Kilogram" and self.end.currentText() == "Ton":
            kgt1.setWindowTitle("kg to t")
            kgt1.exec()





        elif self.chose.currentText() == "Hectogram" and self.end.currentText() == "Kilogram":
            hgkg1.setWindowTitle("hg to kg")
            hgkg1.exec()
        elif self.chose.currentText() == "Hectogram" and self.end.currentText() == "Dekagram":
            hgdag1.setWindowTitle("hg to dag")
            hgdag1.exec()
        elif self.chose.currentText() == "Hectogram" and self.end.currentText() == "Gram":
            hgg1.setWindowTitle("hg to g")
            hgg1.exec()
        elif self.chose.currentText() == "Hectogram" and self.end.currentText() == "Decigram":
            hgdg1.setWindowTitle("hg to dg")
            hgdg1.exec()
        elif self.chose.currentText() == "Hectogram" and self.end.currentText() == "Centigram":
            hgcg1.setWindowTitle("hg to cg")
            hgcg1.exec()
        elif self.chose.currentText() == "Hectogram" and self.end.currentText() == "Milligram":
            hgmg1.setWindowTitle("hg to mg")
            hgmg1.exec()
        elif self.chose.currentText() == "Hectogram" and self.end.currentText() == "Pound":
            hglb1.setWindowTitle("hg to lb")
            hglb1.exec()
        elif self.chose.currentText() == "Hectogram" and self.end.currentText() == "Ounce":
            hgoz1.setWindowTitle("hg to oz")
            hgoz1.exec()
        elif self.chose.currentText() == "Hectogram" and self.end.currentText() == "Ton":
            hgt1.setWindowTitle("hg to t")
            hgt1.exec()





        elif self.chose.currentText() == "Dekagram" and self.end.currentText() == "Kilogram":
            dagkg1.setWindowTitle("dag to kg")
            dagkg1.exec()
        elif self.chose.currentText() == "Dekagram" and self.end.currentText() == "Hectogram":
            daghg1.setWindowTitle("dag to hg")
            daghg1.exec()
        elif self.chose.currentText() == "Dekagram" and self.end.currentText() == "Gram":
            dagg1.setWindowTitle("dag to g")
            dagg1.exec()
        elif self.chose.currentText() == "Dekagram" and self.end.currentText() == "Decigram":
            dagdg1.setWindowTitle("dag to dg")
            dagdg1.exec()
        elif self.chose.currentText() == "Dekagram" and self.end.currentText() == "Centigram":
            dagcg1.setWindowTitle("dag to cg")
            dagcg1.exec()
        elif self.chose.currentText() == "Dekagram" and self.end.currentText() == "Milligram":
            dagmg1.setWindowTitle("dag to mg")
            dagmg1.exec()
        elif self.chose.currentText() == "Dekagram" and self.end.currentText() == "Pound":
            daglb1.setWindowTitle("dag to lb")
            daglb1.exec()
        elif self.chose.currentText() == "Dekagram" and self.end.currentText() == "Ounce":
            dagoz1.setWindowTitle("dag to oz")
            dagoz1.exec()
        elif self.chose.currentText() == "Dekagram" and self.end.currentText() == "Ton":
            dagt1.setWindowTitle("dag to t")
            dagt1.exec()




        elif self.chose.currentText() == "Gram" and self.end.currentText() == "Kilogram":
            gkg1.setWindowTitle("g to kg")
            gkg1.exec()
        elif self.chose.currentText() == "Gram" and self.end.currentText() == "Hectogram":
            ghg1.setWindowTitle("g to hg")
            ghg1.exec()
        elif self.chose.currentText() == "Gram" and self.end.currentText() == "Dekagram":
            gdag1.setWindowTitle("g to dag")
            gdag1.exec()
        elif self.chose.currentText() == "Gram" and self.end.currentText() == "Decigram":
            gdg1.setWindowTitle("g to dg")
            gdg1.exec()
        elif self.chose.currentText() == "Gram" and self.end.currentText() == "Centigram":
            gcg1.setWindowTitle("g to cg")
            gcg1.exec()
        elif self.chose.currentText() == "Gram" and self.end.currentText() == "Milligram":
            gmg1.setWindowTitle("g to mg")
            gmg1.exec()
        elif self.chose.currentText() == "Gram" and self.end.currentText() == "Pound":
            glb1.setWindowTitle("g to lb")
            glb1.exec()
        elif self.chose.currentText() == "Gram" and self.end.currentText() == "Ounce":
            goz1.setWindowTitle("g to oz")
            goz1.exec()
        elif self.chose.currentText() == "Gram" and self.end.currentText() == "Ton":
            gt1.setWindowTitle("g to t")
            gt1.exec()



        elif self.chose.currentText() == "Decigram" and self.end.currentText() == "Kilogram":
            dgkg1.setWindowTitle("dg to kg")
            dgkg1.exec()
        elif self.chose.currentText() == "Decigram" and self.end.currentText() == "Hectogram":
            dghg1.setWindowTitle("dg to hg")
            dghg1.exec()
        elif self.chose.currentText() == "Decigram" and self.end.currentText() == "Dekagram":
            dgdag1.setWindowTitle("dg to dag")
            dgdag1.exec()
        elif self.chose.currentText() == "Decigram" and self.end.currentText() == "Gram":
            dgg1.setWindowTitle("dg to g")
            dgg1.exec()
        elif self.chose.currentText() == "Decigram" and self.end.currentText() == "Centigram":
            dgcg1.setWindowTitle("dg to cg")
            dgcg1.exec()
        elif self.chose.currentText() == "Decigram" and self.end.currentText() == "Milligram":
            dgmg1.setWindowTitle("dg to mg")
            dgmg1.exec()
        elif self.chose.currentText() == "Decigram" and self.end.currentText() == "Pound":
            dglb1.setWindowTitle("dg to lb")
            dglb1.exec()
        elif self.chose.currentText() == "Decigram" and self.end.currentText() == "Ounce":
            dgoz1.setWindowTitle("dg to oz")
            dgoz1.exec()
        elif self.chose.currentText() == "Decigram" and self.end.currentText() == "Ton":
            dgt1.setWindowTitle("dg to t")
            dgt1.exec()
            
            
            
            
        elif self.chose.currentText() == "Centigram" and self.end.currentText() == "Kilogram":
            cgkg1.setWindowTitle("cg to kg")
            cgkg1.exec()
        elif self.chose.currentText() == "Centigram" and self.end.currentText() == "Hectogram":
            cghg1.setWindowTitle("cg to hg")
            cghg1.exec()
        elif self.chose.currentText() == "Centigram" and self.end.currentText() == "Dekagram":
            cgdag1.setWindowTitle("cg to dag")
            cgdag1.exec()
        elif self.chose.currentText() == "Centigram" and self.end.currentText() == "Gram":
            cgg1.setWindowTitle("cg to g")
            cgg1.exec()
        elif self.chose.currentText() == "Centigram" and self.end.currentText() == "Decigram":
            cgdg1.setWindowTitle("cg to dg")
            cgdg1.exec()
        elif self.chose.currentText() == "Centigram" and self.end.currentText() == "Milligram":
            cgmg1.setWindowTitle("cg to mg")
            cgmg1.exec()
        elif self.chose.currentText() == "Centigram" and self.end.currentText() == "Pound":
            cglb1.setWindowTitle("cg to lb")
            cglb1.exec()
        elif self.chose.currentText() == "Centigram" and self.end.currentText() == "Ounce":
            cgoz1.setWindowTitle("cg to oz")
            cgoz1.exec()
        elif self.chose.currentText() == "Centigram" and self.end.currentText() == "Ton":
            cgt1.setWindowTitle("cg to t")
            cgt1.exec()



        elif self.chose.currentText() == "Milligram" and self.end.currentText() == "Kilogram":
            mgkg1.setWindowTitle("mg to kg")
            mgkg1.exec()
        elif self.chose.currentText() == "Milligram" and self.end.currentText() == "Hectogram":
            mghg1.setWindowTitle("mg to hg")
            mghg1.exec()
        elif self.chose.currentText() == "Milligram" and self.end.currentText() == "Dekagram":
            mgdag1.setWindowTitle("mg to dag")
            mgdag1.exec()
        elif self.chose.currentText() == "Milligram" and self.end.currentText() == "Gram":
            mgg1.setWindowTitle("mg to g")
            mgg1.exec()
        elif self.chose.currentText() == "Milligram" and self.end.currentText() == "Decigram":
            mgdg1.setWindowTitle("mg to dg")
            mgdg1.exec()
        elif self.chose.currentText() == "Milligram" and self.end.currentText() == "Centigram":
            mgcg1.setWindowTitle("mg to cg")
            mgcg1.exec()
        elif self.chose.currentText() == "Milligram" and self.end.currentText() == "Pound":
            mglb1.setWindowTitle("mg to lb")
            mglb1.exec()
        elif self.chose.currentText() == "Milligram" and self.end.currentText() == "Ounce":
            mgoz1.setWindowTitle("mg to oz")
            mgoz1.exec()
        elif self.chose.currentText() == "Milligram" and self.end.currentText() == "Ton":
            mgt1.setWindowTitle("mg to t")
            mgt1.exec()



        elif self.chose.currentText() == "Pound" and self.end.currentText() == "Kilogram":
            lbkg1.setWindowTitle("lb to kg")
            lbkg1.exec()
        elif self.chose.currentText() == "Pound" and self.end.currentText() == "Hectogram":
            lbhg1.setWindowTitle("lb to hg")
            lbhg1.exec()
        elif self.chose.currentText() == "Pound" and self.end.currentText() == "Dekagram":
            lbdag1.setWindowTitle("lb to dag")
            lbdag1.exec()
        elif self.chose.currentText() == "Pound" and self.end.currentText() == "Gram":
            lbg1.setWindowTitle("lb to g")
            lbg1.exec()
        elif self.chose.currentText() == "Pound" and self.end.currentText() == "Decigram":
            lbdg1.setWindowTitle("lb to dg")
            lbdg1.exec()
        elif self.chose.currentText() == "Pound" and self.end.currentText() == "Centigram":
            lbcg1.setWindowTitle("lb to cg")
            lbcg1.exec()
        elif self.chose.currentText() == "Pound" and self.end.currentText() == "Milligram":
            lbmg1.setWindowTitle("lb to mg")
            lbmg1.exec()
        elif self.chose.currentText() == "Pound" and self.end.currentText() == "Ounce":
            lboz1.setWindowTitle("lb to oz")
            lboz1.exec()
        elif self.chose.currentText() == "Pound" and self.end.currentText() == "Ton":
            lbt1.setWindowTitle("lb to t")
            lbt1.exec()



        elif self.chose.currentText() == "Ounce" and self.end.currentText() == "Kilogram":
            ozkg1.setWindowTitle("oz to kg")
            ozkg1.exec()
        elif self.chose.currentText() == "Ounce" and self.end.currentText() == "Hectogram":
            ozhg1.setWindowTitle("oz to hg")
            ozhg1.exec()
        elif self.chose.currentText() == "Ounce" and self.end.currentText() == "Dekagram":
            ozdag1.setWindowTitle("oz to dag")
            ozdag1.exec()
        elif self.chose.currentText() == "Ounce" and self.end.currentText() == "Gram":
            ozg1.setWindowTitle("oz to g")
            ozg1.exec()
        elif self.chose.currentText() == "Ounce" and self.end.currentText() == "Decigram":
            ozdg1.setWindowTitle("oz to dg")
            ozdg1.exec()
        elif self.chose.currentText() == "Ounce" and self.end.currentText() == "Centigram":
            ozcg1.setWindowTitle("oz to cg")
            ozcg1.exec()
        elif self.chose.currentText() == "Ounce" and self.end.currentText() == "Milligram":
            ozmg1.setWindowTitle("oz to mg")
            ozmg1.exec()
        elif self.chose.currentText() == "Ounce" and self.end.currentText() == "Pound":
            ozlb1.setWindowTitle("oz to lb")
            ozlb1.exec()
        elif self.chose.currentText() == "Ounce" and self.end.currentText() == "Ton":
            ozt1.setWindowTitle("oz to t")
            ozt1.exec()



        elif self.chose.currentText() == "Ton" and self.end.currentText() == "Kilogram":
            tkg1.setWindowTitle("t to kg")
            tkg1.exec()
        elif self.chose.currentText() == "Ton" and self.end.currentText() == "Hectogram":
            thg1.setWindowTitle("t to hg")
            thg1.exec()
        elif self.chose.currentText() == "Ton" and self.end.currentText() == "Dekagram":
            tdag1.setWindowTitle("t to dag")
            tdag1.exec()
        elif self.chose.currentText() == "Ton" and self.end.currentText() == "Gram":
            tg1.setWindowTitle("t to g")
            tg1.exec()
        elif self.chose.currentText() == "Ton" and self.end.currentText() == "Decigram":
            tdg1.setWindowTitle("t to dg")
            tdg1.exec()
        elif self.chose.currentText() == "Ton" and self.end.currentText() == "Centigram":
            tcg1.setWindowTitle("t to cg")
            tcg1.exec()
        elif self.chose.currentText() == "Ton" and self.end.currentText() == "Milligram":
            tmg1.setWindowTitle("t to mg")
            tmg1.exec()
        elif self.chose.currentText() == "Ton" and self.end.currentText() == "Pound":
            tlb1.setWindowTitle("t to lb")
            tlb1.exec()
        elif self.chose.currentText() == "Ton" and self.end.currentText() == "Ounce":
            toz1.setWindowTitle("t to oz")
            toz1.exec()
            
            
            
        else :
            lert = QMessageBox()
            lert.setText("Choose a Valid Option")
            lert.setWindowTitle("Error")
            lert.exec()      

        