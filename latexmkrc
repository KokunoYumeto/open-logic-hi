# संपूर्ण पाठ, पाठ्यपुस्तकों और अंशों के लिए latexmk की सेटिंग
$pdf_mode = 5;

# PDF के नाम में भाषा जोड़ें: open-logic-complete-hi.pdf
$jobname = '%A-hi';

# पाठ्यपुस्तकों की शब्दावली
add_cus_dep('glo','gls',0,'olgloss');
sub olgloss {
  my ($base)=@_;
  return system('makeindex','-s',"$base.ist",'-t',"$base.glg",'-o',"$base.gls","$base.glo");
}
