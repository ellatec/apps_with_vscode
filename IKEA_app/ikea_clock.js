// Stuffie World Clock App - Fullscreen with Moving IKEA Animals
import React, { useState, useEffect } from 'react';

const plushies = [
  {
    name: "Blåhaj",
    image: "/images/blahaj.png",
    happyImage: "/images/blahaj_happy.png",
    restrictVertical: true,
    moveInterval: 3000
  },
  {
    name: "Djungelskog",
    image: "/images/djungelskog.png",
    happyImage: "/images/djungelskog_happy.png",
    moveInterval: 4000
  },
  {
    name: "Jättelik Alien",
    image: "/images/alien.png",
    happyImage: "/images/alien_happy.png",
    moveInterval: 3500
  },
  {
    name: "Jättelik Octopus",
    image: "/images/octopus.png",
    happyImage: "/images/octopus_happy.png",
    moveInterval: 4500
  },
  {
    name: "Gosig Golden Retriever",
    image: "/images/dog.png",
    happyImage: "/images/dog_happy.png",
    moveInterval: 5000
  }
];

export default function StuffieClock() {
  const [currentTime, setCurrentTime] = useState('');
  const [petStates, setPetStates] = useState(
    plushies.map(pet => ({
      isHappy: false,
      position: randomPosition(pet.restrictVertical)
    }))
  );

  function randomPosition(restrictShark = false) {
    const top = restrictShark ? Math.random() * 25 + 70 : Math.random() * 70 + 10;
    return {
      top: `${top}%`,
      left: `${Math.random() * 70 + 10}%`
    };
  }

  useEffect(() => {
    const interval = setInterval(() => {
      const now = new Date();
      const options = {
        timeZone: 'America/Los_Angeles',
        hour: '2-digit',
        minute: '2-digit',
        hour12: true
      };
      setCurrentTime(now.toLocaleTimeString('en-US', options));
    }, 1000);
    return () => clearInterval(interval);
  }, []);

  useEffect(() => {
    const intervals = plushies.map((pet, i) =>
      setInterval(() => {
        setPetStates(prev =>
          prev.map((state, idx) =>
            idx === i ? { ...state, position: randomPosition(plushies[idx].restrictVertical) } : state
          )
        );
      }, pet.moveInterval)
    );

    return () => intervals.forEach(clearInterval);
  }, []);

  const handlePat = index => {
    setPetStates(prev =>
      prev.map((state, i) =>
        i === index ? { ...state, isHappy: true } : state
      )
    );
    setTimeout(() => {
      setPetStates(prev =>
        prev.map((state, i) =>
          i === index ? { ...state, isHappy: false } : state
        )
      );
    }, 2000);
  };

  return (
    <div
      className="w-screen h-screen relative overflow-hidden"
      style={{
        backgroundImage: "url('/images/ocean_background.png')",
        backgroundSize: 'cover',
        backgroundPosition: 'center'
      }}
    >
      {/* Time Display */}
      <div className="absolute z-10 top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 text-white text-6xl font-bold bg-black bg-opacity-40 px-6 py-3 rounded-xl">
        {currentTime}
      </div>

      {/* Floating Plushies */}
      {plushies.map((pet, i) => (
        <img
          key={i}
          src={petStates[i].isHappy ? pet.happyImage : pet.image}
          alt={pet.name}
          className="absolute w-32 transition-all duration-1000 cursor-pointer z-20"
          style={petStates[i].position}
          onClick={() => handlePat(i)}
        />
      ))}
    </div>
  );
}
