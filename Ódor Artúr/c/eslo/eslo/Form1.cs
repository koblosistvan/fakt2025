using System.Net.Http.Headers;

namespace eslo
{
    public partial class Form1 : Form
    {
        int tomb_hossz = 10;
        public Form1()
        {
            InitializeComponent();
        }

        int[] x = new int[10];


        private void Form1_Load(object sender, EventArgs e)
        {
            Random veletlen = new Random();

            int i;
            for (i = 0; i < tomb_hossz; i++)
            {
                x[i] = veletlen.Next(1, 101);
                listBox1.Items.Add(x[i]);


            }

        }

        private void button1_Click(object sender, EventArgs e)
        {
            int db;
            db = 0;
            int i;
            for (i = 0; i < tomb_hossz; i++)
            {
                if (x[i] > 50) db++;
            }
            listBox2.Items.Add(db);



        }

        private void button2_Click(object sender, EventArgs e)
        {
            int legnagyobb = x[0];
            int i;
            for (i = 1; i < tomb_hossz; i++)
            {
                if (x[i] > legnagyobb) legnagyobb = x[i];
            }
            MessageBox.Show("Max: " + legnagyobb);
        }

        private void button3_Click(object sender, EventArgs e)
        {
            int i, t = 0, index = 0;
            for (i = 0; i < tomb_hossz; i++)
            {
                if (x[i] % 13 == 0)
                {
                    t++;
                    index = i;
                }
            }
            if (t > 0) MessageBox.Show("Van a listában 13-mal osztható szám");
            else MessageBox.Show("Nincs 13 a listában");
        }

        private void button5_Click(object sender, EventArgs e)
        {
            int i;
            double atlag = 0, sum = 0;
            for (i = 0; i < tomb_hossz; i++)
            {
                sum += x[i];
            }
            atlag = sum / tomb_hossz;
            MessageBox.Show("Átlag: " + atlag);
        }

        private void button4_Click(object sender, EventArgs e)
        {
            for(int i = 0;i < tomb_hossz; i++)
            {
                MessageBox.Show("Sipi Sipi Sipi")
            }
        }
    }
}
