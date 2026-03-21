from paper_angent import PaperAgent
import argparse #作用是读取命令行的参数

if __name__ == "__main__":
    #pa = PaperAgent("paper.pdf","output.md")
    #pa.read_it()  
    parser = argparse.ArgumentParser(description="Paper Agent")
    parser.add_argument("--pdf_path",type=str,help="Path to the PDF file")
    parser.add_argument("--output_path",type=str,help="Path to the output markdown file")
    args = parser.parse_args()
    #这时候跑程序就要传参数 python main.py --pdf_path=paper.pdf --output_path=output.md
    pa = PaperAgent(args.pdf_path,args.output_path)
    pa.read_it()