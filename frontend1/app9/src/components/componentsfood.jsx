import React from 'react';

const foodItems = [
    {
        name: 'Pizza',
        price: '150',
        description: 'Classic Italian pizza with fresh ingredients.',
        image: '../assets/pizza.png'
    },
    {
        name: 'Burger',
        price: '100',
        description: 'Juicy beef burger with all the fixings.',
        image: '../assets/burger.png'
    },
    {
        name: 'Fries',
        price: '80',
        description: 'Crispy golden fries, perfect as a side.',
        image: '../assets/frunchfries.png'
    },
    {
        name: 'Chicken Fried Rice',
        price: '120',
        description: 'Flavorful fried rice with tender chicken pieces.',
        image: '../assets/Chickenfriedrice.png'
    },
    {
        name: 'Dosa',
        price: '40',
        description: 'Delicious South Indian dosa with chutney.',
        image: '../assets/Dosa.png'
    },
    {
        name: 'Idli',
        price: '6',
        description: 'Soft and fluffy idlis, a South Indian delicacy.',
        image: '../assets/Idli.png' 
    }
];

const ComponentsFood = () => {
    return (
        <div className="food-container">  
            <h2>Our Delicious Menu</h2>
            <div className="food-items">
                {foodItems.map((item, index) => (
                    <div className="food-item" key={index}>
                        <img src={item.image} alt={item.name} style={{width:'200px', height:'200px', borderRadius:'50%'}} />
                        <h3 style={{color: 'red'}}>{item.name}</h3>
                        <h3>{item.price}</h3>
                        <p>{item.description}</p>
                    </div>
                ))}
            </div>
        </div>      
    );
};

export default ComponentsFood;