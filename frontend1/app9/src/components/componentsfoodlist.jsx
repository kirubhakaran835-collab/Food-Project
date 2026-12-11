import React from 'react';
import pizza from '../assets/pizza.jpg';
import burger from '../assets/burger.jpg';
import fruchfries from '../assets/frunchfries.jpg';
import Chickenfriedrice from '../assets/Chickenfriedrice.jpg';
import Dosa from '../assets/Dosa.jpg';
import Idli from '../assets/Idli.jpg';
import Curdrice from '../assets/Curdrice.jpg';
import vada from '../assets/vada.jpg';
import './componentsfood.css';
    
const ComponentsFood = () => {
    return (
        <div className="food-container">  
            <h2>Our Delicious Menu</h2>
            <div className="food-items">
                <div className="food-item">
                    <img src={pizza} alt="Pizza" />
                    <h3>Pizza</h3>
                    <p>Classic Italian pizza with fresh ingredients.</p>
                </div>
                <div className="food-item">
                    <img src={burger} alt="Burger" />       
                    <h3>Burger</h3>
                    <p>Juicy beef burger with all the fixings.</p>
                </div>  
                <div className="food-item"> 
                    <img src={fruchfries} alt="Frunch Fries" />
                    <h3>Fries</h3>      
                    <p>Crispy golden fries, perfect as a side.</p>
                </div>      
                <div className="food-item">
                    <img src={Chickenfriedrice} alt="Chicken Fried Rice" />
                    <h3>Chicken Fried Rice</h3>
                    <p>Flavorful fried rice with tender chicken pieces.</p>         
                </div>
                <div className="food-item">
                    <img src={Dosa} alt="Dosa" />
                    <h3>Dosa</h3>   
                    <p>Delicious South Indian dosa with chutney.</p>
                </div>  
                <div className="food-item">
                    <img src={Idli} alt="Idli" />
                    <h3>Idli</h3>       
                    <p>Soft and fluffy idlis, a South Indian delicacy.</p>
                </div>

                <div className="food-item">
                    <img src={Curdrice} alt="Curdrice" />
                    <h3>Curd Rice</h3>
                    <p>Simple and comforting curd rice dish.</p>
                    </div>
                <div className="food-item">
                    <img src={vada} alt="vada" />
                    <h3>Vada</h3>
                    <p>Simple and comforting vada.</p>
                    </div>
            </div>
        </div>
    );
};

export default ComponentsFood;